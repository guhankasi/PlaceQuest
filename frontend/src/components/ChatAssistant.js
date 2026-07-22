import { useState, useRef, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { motion, AnimatePresence } from 'framer-motion';
import { MessageCircle, X, Send, Sparkles, Loader2, Lock } from 'lucide-react';
import { Button } from '@/components/ui/button';
import { useAuth } from '@/context/AuthContext';
import { toast } from 'sonner';

const API_URL = process.env.REACT_APP_BACKEND_URL;
const STORAGE_KEY = 'placequest-chat-session';

const SUGGESTIONS = [
  'Plan a 5-day Rajasthan trip',
  'Best hill stations for December',
  'What to eat in Varanasi',
  'Hidden beaches in South India',
];

// Safe React node renderer for lightweight markdown (bullets, bold, italics, inline code)
// NO dangerouslySetInnerHTML — every character is rendered through React's escaping
function renderInline(text) {
  const tokens = [];
  let remaining = text;
  let key = 0;
  // Match **bold**, *italic*, `code` in order
  const pattern = /(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)/;
  while (remaining.length > 0) {
    const match = remaining.match(pattern);
    if (!match) {
      tokens.push(<span key={`t-${key++}`}>{remaining}</span>);
      break;
    }
    const idx = match.index;
    if (idx > 0) {
      tokens.push(<span key={`t-${key++}`}>{remaining.slice(0, idx)}</span>);
    }
    const token = match[0];
    if (token.startsWith('**')) {
      tokens.push(<strong key={`b-${key++}`}>{token.slice(2, -2)}</strong>);
    } else if (token.startsWith('`')) {
      tokens.push(
        <code key={`c-${key++}`} className="px-1 py-0.5 rounded bg-slate-200 dark:bg-white/10 text-xs">
          {token.slice(1, -1)}
        </code>
      );
    } else {
      tokens.push(<em key={`i-${key++}`}>{token.slice(1, -1)}</em>);
    }
    remaining = remaining.slice(idx + token.length);
  }
  return tokens;
}

function renderContent(text) {
  const lines = text.split('\n');
  return lines.map((line, i) => {
    const key = `line-${i}-${line.slice(0, 20)}`;
    if (/^\s*[-•*]\s+/.test(line)) {
      const content = line.replace(/^\s*[-•*]\s+/, '');
      return (
        <div key={key} className="flex gap-2 my-1">
          <span className="text-emerald-800 dark:text-[#D4AF37]">•</span>
          <span>{renderInline(content)}</span>
        </div>
      );
    }
    if (/^#{1,3}\s+/.test(line)) {
      const content = line.replace(/^#{1,3}\s+/, '');
      return <div key={key} className="font-semibold mt-2 mb-1">{content}</div>;
    }
    if (line.trim() === '') return <div key={key} className="h-2" />;
    return <div key={key} className="my-0.5">{renderInline(line)}</div>;
  });
}

export const ChatAssistant = () => {
  const navigate = useNavigate();
  const { user } = useAuth();
  const [open, setOpen] = useState(false);
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [streaming, setStreaming] = useState(false);
  const [sessionId, setSessionId] = useState(() => localStorage.getItem(STORAGE_KEY) || '');
  const messagesEndRef = useRef(null);
  const abortRef = useRef(null);

  // Load prior history on open (only when authenticated)
  useEffect(() => {
    if (open && user && sessionId && messages.length === 0) {
      fetch(`${API_URL}/api/chat/history/${sessionId}`, { credentials: 'include' })
        .then(r => r.ok ? r.json() : { messages: [] })
        .then(d => setMessages(d.messages || []))
        .catch(err => console.error('Failed to load chat history:', err));
    }
  }, [open, sessionId, messages.length, user]);

  // Autoscroll
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth', block: 'end' });
  }, [messages]);

  const sendMessage = async (text) => {
    const userMsg = text.trim();
    if (!userMsg || streaming) return;

    setInput('');
    setMessages((prev) => [
      ...prev,
      { role: 'user', content: userMsg, timestamp: new Date().toISOString() },
      { role: 'assistant', content: '', timestamp: new Date().toISOString(), streaming: true },
    ]);
    setStreaming(true);

    try {
      const controller = new AbortController();
      abortRef.current = controller;

      const response = await fetch(`${API_URL}/api/chat/stream`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        credentials: 'include',
        signal: controller.signal,
        body: JSON.stringify({ message: userMsg, session_id: sessionId || null }),
      });

      if (response.status === 401) {
        toast.error('Please sign in to chat with Claude');
        setMessages((prev) => prev.filter((m) => m.role !== 'assistant' || m.content));
        navigate('/login');
        return;
      }
      if (!response.ok || !response.body) {
        throw new Error('Chat request failed');
      }

      const reader = response.body.getReader();
      const decoder = new TextDecoder();
      let buffer = '';

      while (true) {
        const { done, value } = await reader.read();
        if (done) break;
        buffer += decoder.decode(value, { stream: true });

        // Parse SSE events (separated by double newline)
        const events = buffer.split('\n\n');
        buffer = events.pop() || '';

        for (const evtRaw of events) {
          const lines = evtRaw.split('\n');
          let eventName = 'message';
          let dataStr = '';
          for (const l of lines) {
            if (l.startsWith('event:')) eventName = l.slice(6).trim();
            else if (l.startsWith('data:')) dataStr += l.slice(5).trim();
          }
          if (!dataStr) continue;
          try {
            const payload = JSON.parse(dataStr);
            if (eventName === 'session' && payload.session_id) {
              setSessionId(payload.session_id);
              localStorage.setItem(STORAGE_KEY, payload.session_id);
            } else if (payload.delta) {
              setMessages((prev) => {
                const next = [...prev];
                const last = next[next.length - 1];
                if (last && last.role === 'assistant') {
                  next[next.length - 1] = { ...last, content: last.content + payload.delta };
                }
                return next;
              });
            } else if (payload.error) {
              toast.error('Claude: ' + payload.error);
            }
          } catch (e) {
            console.warn('Failed to parse SSE chunk:', dataStr.slice(0, 100), e);
          }
        }
      }

      // Mark last message no-longer-streaming
      setMessages((prev) => {
        const next = [...prev];
        const last = next[next.length - 1];
        if (last?.streaming) next[next.length - 1] = { ...last, streaming: false };
        return next;
      });
    } catch (e) {
      if (e.name !== 'AbortError') {
        toast.error('Chat failed. Please try again.');
        setMessages((prev) => prev.filter((m) => m.content || m.role === 'user'));
      }
    } finally {
      setStreaming(false);
      abortRef.current = null;
    }
  };

  const handleKeyDown = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      sendMessage(input);
    }
  };

  return (
    <>
      {/* Floating trigger */}
      <motion.button
        data-testid="chat-toggle-button"
        onClick={() => setOpen((v) => !v)}
        initial={{ scale: 0, rotate: -90 }}
        animate={{ scale: 1, rotate: 0 }}
        whileHover={{ scale: 1.05 }}
        whileTap={{ scale: 0.95 }}
        transition={{ type: 'spring', stiffness: 300, damping: 20 }}
        className="fixed bottom-6 right-6 z-50 h-14 w-14 rounded-full bg-gradient-to-br from-emerald-800 to-emerald-900 dark:from-[#D4AF37] dark:to-[#B8952F] shadow-2xl flex items-center justify-center text-white dark:text-black"
        aria-label={open ? 'Close chat' : 'Open Claude Travel Assistant'}
      >
        {open ? <X className="w-6 h-6" /> : <MessageCircle className="w-6 h-6" />}
      </motion.button>

      {/* Chat panel */}
      <AnimatePresence>
        {open && (
          <motion.div
            initial={{ opacity: 0, y: 20, scale: 0.95 }}
            animate={{ opacity: 1, y: 0, scale: 1 }}
            exit={{ opacity: 0, y: 20, scale: 0.95 }}
            transition={{ type: 'spring', stiffness: 260, damping: 22 }}
            data-testid="chat-panel"
            className="fixed bottom-24 right-6 z-50 w-[95vw] max-w-md h-[70vh] max-h-[600px] rounded-2xl shadow-2xl overflow-hidden flex flex-col bg-white dark:bg-[#0F0F0F] border border-slate-200 dark:border-white/10"
          >
            {/* Header */}
            <div className="px-5 py-4 border-b border-slate-200 dark:border-white/10 bg-gradient-to-br from-emerald-800 to-emerald-900 dark:from-[#141414] dark:to-[#0A0A0A] text-white">
              <div className="flex items-center gap-3">
                <div className="w-10 h-10 rounded-full bg-white/10 dark:bg-[#D4AF37]/20 flex items-center justify-center">
                  <Sparkles className="w-5 h-5 text-white dark:text-[#D4AF37]" />
                </div>
                <div>
                  <div className="text-sm font-medium flex items-center gap-2">
                    Travel Assistant
                    <span className="text-[10px] uppercase tracking-widest px-1.5 py-0.5 rounded bg-white/10 dark:bg-[#D4AF37]/20 text-white/80 dark:text-[#D4AF37]">
                      Claude
                    </span>
                  </div>
                  <div className="text-xs text-white/60">Ask about any place in India</div>
                </div>
              </div>
            </div>

            {/* Messages */}
            <div className="flex-1 overflow-y-auto px-4 py-4 space-y-3">
              {!user ? (
                <div className="h-full flex flex-col items-center justify-center text-center px-4" data-testid="chat-login-prompt">
                  <div className="w-16 h-16 rounded-full bg-emerald-800/10 dark:bg-[#D4AF37]/10 flex items-center justify-center mb-4">
                    <Lock className="w-8 h-8 text-emerald-800 dark:text-[#D4AF37]" />
                  </div>
                  <h3 className="text-lg font-medium mb-2">Sign in to chat with Claude</h3>
                  <p className="text-sm text-slate-600 dark:text-slate-400 mb-6">
                    Your personal AI travel assistant is available for signed-in explorers. Sign in with Google to start planning your next adventure.
                  </p>
                  <Button
                    data-testid="chat-signin-button"
                    onClick={() => { setOpen(false); navigate('/login'); }}
                    className="bg-emerald-800 hover:bg-emerald-900 dark:bg-[#D4AF37] dark:hover:bg-[#C4A030] text-white dark:text-black"
                  >
                    <Sparkles className="w-4 h-4 mr-2" />
                    Sign In to Continue
                  </Button>
                </div>
              ) : messages.length === 0 ? (
                <div className="text-center py-6">
                  <p className="text-sm text-slate-600 dark:text-slate-400 mb-4">
                    Hi {user.name?.split(' ')[0] || 'traveler'}! I'm your travel assistant powered by Claude. Ask me anything about exploring India.
                  </p>
                  <div className="space-y-2">
                    {SUGGESTIONS.map((s, i) => (
                      <button
                        key={i}
                        data-testid={`chat-suggestion-${i}`}
                        onClick={() => sendMessage(s)}
                        className="w-full text-left text-sm px-3 py-2 rounded-lg border border-slate-200 dark:border-white/10 hover:bg-emerald-800/5 dark:hover:bg-[#D4AF37]/10 transition-colors"
                      >
                        {s}
                      </button>
                    ))}
                  </div>
                </div>
              ) : null}

              {user && messages.map((msg, i) => (
                <div
                  key={i}
                  data-testid={`chat-message-${msg.role}-${i}`}
                  className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}
                >
                  <div
                    className={`max-w-[85%] px-4 py-2.5 rounded-2xl text-sm leading-relaxed ${
                      msg.role === 'user'
                        ? 'bg-emerald-800 dark:bg-[#D4AF37] text-white dark:text-black rounded-br-sm'
                        : 'bg-slate-100 dark:bg-white/5 text-slate-800 dark:text-slate-200 rounded-bl-sm'
                    }`}
                  >
                    {msg.role === 'assistant' ? (
                      <div>
                        {renderContent(msg.content)}
                        {msg.streaming && (
                          <span className="inline-block w-1.5 h-4 ml-0.5 bg-emerald-800 dark:bg-[#D4AF37] animate-pulse align-middle" />
                        )}
                      </div>
                    ) : (
                      <div className="whitespace-pre-wrap">{msg.content}</div>
                    )}
                  </div>
                </div>
              ))}
              <div ref={messagesEndRef} />
            </div>

            {/* Input */}
            {user && (
              <div className="border-t border-slate-200 dark:border-white/10 p-3 bg-white dark:bg-[#0F0F0F]">
                <div className="flex gap-2 items-end">
                  <textarea
                    data-testid="chat-input"
                    value={input}
                    onChange={(e) => setInput(e.target.value)}
                    onKeyDown={handleKeyDown}
                    rows={1}
                    placeholder="Ask about a place, plan a trip..."
                    className="flex-1 resize-none rounded-xl border border-slate-200 dark:border-white/10 bg-slate-50 dark:bg-white/5 px-3 py-2 text-sm focus:outline-none focus:border-emerald-800 dark:focus:border-[#D4AF37] max-h-32"
                    disabled={streaming}
                  />
                  <Button
                    data-testid="chat-send-button"
                    onClick={() => sendMessage(input)}
                    disabled={!input.trim() || streaming}
                    size="icon"
                    className="h-10 w-10 rounded-xl bg-emerald-800 hover:bg-emerald-900 dark:bg-[#D4AF37] dark:hover:bg-[#C4A030] text-white dark:text-black"
                  >
                    {streaming ? <Loader2 className="w-4 h-4 animate-spin" /> : <Send className="w-4 h-4" />}
                  </Button>
                </div>
                <p className="text-[10px] text-slate-400 mt-2 text-center">
                  Powered by Anthropic Claude Sonnet 4.6
                </p>
              </div>
            )}
          </motion.div>
        )}
      </AnimatePresence>
    </>
  );
};
