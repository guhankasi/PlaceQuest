import { useState, useEffect, useCallback } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import { MapPin, Share2, Twitter, Copy, Award, Stamp, ArrowLeft, Sparkles } from 'lucide-react';
import { Button } from '@/components/ui/button';
import { Card } from '@/components/ui/card';
import { ThemeToggle } from '@/components/ThemeToggle';
import { toast } from 'sonner';
import axios from 'axios';

const API_URL = process.env.REACT_APP_BACKEND_URL;

// Stamp color palette - rotates through vintage passport ink colors
const STAMP_COLORS = [
  { border: '#8B4513', text: '#5D2E0C', bg: 'rgba(139, 69, 19, 0.05)' },   // saddle brown
  { border: '#1E3A5F', text: '#0F2545', bg: 'rgba(30, 58, 95, 0.05)' },     // deep navy
  { border: '#7C2D12', text: '#4A1B0A', bg: 'rgba(124, 45, 18, 0.05)' },   // rust
  { border: '#1F4E3D', text: '#0F3025', bg: 'rgba(31, 78, 61, 0.05)' },     // forest
  { border: '#6B2C5F', text: '#421C3A', bg: 'rgba(107, 44, 95, 0.05)' },   // vintage plum
];

export const Passport = () => {
  const { userId } = useParams();
  const navigate = useNavigate();
  const [passport, setPassport] = useState(null);
  const [loading, setLoading] = useState(true);
  const [shareOpen, setShareOpen] = useState(false);

  const fetchPassport = useCallback(async () => {
    try {
      setLoading(true);
      const res = await axios.get(`${API_URL}/api/passport/${userId}`);
      setPassport(res.data);
    } catch (error) {
      console.error('Failed to fetch passport:', error);
      toast.error('Passport not found');
    } finally {
      setLoading(false);
    }
  }, [userId]);

  useEffect(() => {
    fetchPassport();
  }, [fetchPassport]);

  const shareUrl = window.location.href;
  const shareText = passport
    ? `Check out ${passport.user.name}'s Travel Passport — ${passport.visited_count} places explored as a ${passport.level} on PlaceQuest!`
    : 'Check out my Travel Passport on PlaceQuest!';

  const shareToTwitter = () => {
    const url = `https://twitter.com/intent/tweet?text=${encodeURIComponent(shareText)}&url=${encodeURIComponent(shareUrl)}`;
    window.open(url, '_blank', 'width=550,height=420');
  };

  const shareToWhatsApp = () => {
    const url = `https://wa.me/?text=${encodeURIComponent(shareText + ' ' + shareUrl)}`;
    window.open(url, '_blank');
  };

  const shareToFacebook = () => {
    const url = `https://www.facebook.com/sharer/sharer.php?u=${encodeURIComponent(shareUrl)}`;
    window.open(url, '_blank', 'width=550,height=420');
  };

  const copyLink = async () => {
    try {
      await navigator.clipboard.writeText(shareUrl);
      toast.success('Link copied to clipboard!');
    } catch (err) {
      toast.error('Could not copy link');
    }
  };

  const nativeShare = async () => {
    if (navigator.share) {
      try {
        await navigator.share({
          title: `${passport?.user?.name}'s Travel Passport`,
          text: shareText,
          url: shareUrl,
        });
      } catch (err) {
        // AbortError = user cancelled the share sheet (expected UX flow); log others
        if (err?.name !== 'AbortError') {
          console.warn('Native share failed:', err);
        }
      }
    } else {
      setShareOpen(!shareOpen);
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-[#FDFBF7] dark:bg-[#0A0A0A]">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-emerald-800 dark:border-[#D4AF37]"></div>
      </div>
    );
  }

  if (!passport) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-[#FDFBF7] dark:bg-[#0A0A0A]">
        <div className="text-center">
          <Stamp className="w-16 h-16 mx-auto mb-4 text-slate-400" />
          <p className="text-xl text-slate-600 dark:text-slate-400">Passport not found</p>
          <Button onClick={() => navigate('/')} className="mt-4">
            Go Home
          </Button>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-[#FDFBF7] dark:bg-[#0A0A0A]">
      {/* Header */}
      <header className="sticky top-0 z-50 glass border-b border-white/20">
        <div className="max-w-7xl mx-auto px-6 py-4 flex items-center justify-between">
          <Button
            variant="ghost"
            onClick={() => navigate(-1)}
            className="hover:bg-emerald-800/10 dark:hover:bg-[#D4AF37]/10"
            data-testid="passport-back-button"
          >
            <ArrowLeft className="w-4 h-4 mr-2" />
            Back
          </Button>
          <div className="flex items-center gap-2 cursor-pointer" onClick={() => navigate('/')}>
            <MapPin className="w-8 h-8 text-emerald-800 dark:text-[#D4AF37]" />
            <span className="text-2xl font-light tracking-tight">PlaceQuest</span>
          </div>
          <ThemeToggle />
        </div>
      </header>

      <div className="max-w-5xl mx-auto px-6 py-12">
        {/* Passport Cover */}
        <motion.div
          initial={{ opacity: 0, y: 30, rotateX: -20 }}
          animate={{ opacity: 1, y: 0, rotateX: 0 }}
          transition={{ duration: 0.8 }}
          className="relative mb-12"
        >
          <Card
            data-testid="passport-cover"
            className="relative overflow-hidden border-2 border-emerald-900/20 dark:border-[#D4AF37]/30"
            style={{
              background: 'linear-gradient(135deg, #1a3a2e 0%, #0f2419 50%, #1a3a2e 100%)',
              boxShadow: '0 20px 60px rgba(0,0,0,0.3), inset 0 0 60px rgba(212, 175, 55, 0.05)',
            }}
          >
            {/* Vintage texture overlay */}
            <div
              className="absolute inset-0 opacity-10"
              style={{
                backgroundImage: `url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='100' height='100' viewBox='0 0 100 100'%3E%3Cfilter id='noise'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' /%3E%3C/filter%3E%3Crect width='100' height='100' filter='url(%23noise)' opacity='0.4'/%3E%3C/svg%3E")`,
            }}
          />

            <div className="relative p-8 md:p-12">
              {/* Corner ornaments */}
              <div className="absolute top-4 left-4 w-12 h-12 border-t-2 border-l-2 border-[#D4AF37] opacity-60" />
              <div className="absolute top-4 right-4 w-12 h-12 border-t-2 border-r-2 border-[#D4AF37] opacity-60" />
              <div className="absolute bottom-4 left-4 w-12 h-12 border-b-2 border-l-2 border-[#D4AF37] opacity-60" />
              <div className="absolute bottom-4 right-4 w-12 h-12 border-b-2 border-r-2 border-[#D4AF37] opacity-60" />

              <div className="text-center space-y-6 text-[#F4E4BC]">
                <div className="flex items-center justify-center gap-3">
                  <Sparkles className="w-6 h-6 text-[#D4AF37]" />
                  <p className="text-xs uppercase tracking-[0.4em] text-[#D4AF37]">
                    PlaceQuest Travel Passport
                  </p>
                  <Sparkles className="w-6 h-6 text-[#D4AF37]" />
                </div>

                <div className="flex flex-col items-center gap-4">
                  {passport.user.picture ? (
                    <img
                      src={passport.user.picture}
                      alt={passport.user.name}
                      className="w-24 h-24 rounded-full border-4 border-[#D4AF37] object-cover"
                    />
                  ) : (
                    <div className="w-24 h-24 rounded-full border-4 border-[#D4AF37] bg-[#D4AF37]/20 flex items-center justify-center text-3xl font-serif">
                      {passport.user.name?.[0]?.toUpperCase()}
                    </div>
                  )}
                  <h1
                    data-testid="passport-user-name"
                    className="text-4xl md:text-5xl font-light tracking-tight text-white"
                    style={{ fontFamily: "'Playfair Display', serif" }}
                  >
                    {passport.user.name}
                  </h1>
                </div>

                <div className="flex items-center justify-center gap-4 pt-2">
                  <div className="flex items-center gap-2 px-4 py-2 bg-[#D4AF37]/10 rounded-full border border-[#D4AF37]/30">
                    <Award className="w-4 h-4 text-[#D4AF37]" />
                    <span
                      data-testid="passport-level"
                      className="text-sm font-medium text-[#D4AF37]"
                    >
                      {passport.level}
                    </span>
                  </div>
                  <div className="flex items-center gap-2 px-4 py-2 bg-[#D4AF37]/10 rounded-full border border-[#D4AF37]/30">
                    <Stamp className="w-4 h-4 text-[#D4AF37]" />
                    <span
                      data-testid="passport-visited-count"
                      className="text-sm font-medium text-[#D4AF37]"
                    >
                      {passport.visited_count} {passport.visited_count === 1 ? 'stamp' : 'stamps'}
                    </span>
                  </div>
                </div>
              </div>
            </div>
          </Card>

          {/* Share Actions */}
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ delay: 0.3 }}
            className="mt-6 flex flex-wrap items-center justify-center gap-3"
          >
            <Button
              data-testid="passport-share-button"
              onClick={nativeShare}
              className="bg-emerald-800 hover:bg-emerald-900 dark:bg-[#D4AF37] dark:hover:bg-[#C4A030] text-white dark:text-black"
            >
              <Share2 className="w-4 h-4 mr-2" />
              Share Passport
            </Button>
            <Button
              variant="outline"
              onClick={shareToTwitter}
              className="border-emerald-800/30 dark:border-[#D4AF37]/30"
              data-testid="passport-share-twitter"
            >
              <Twitter className="w-4 h-4 mr-2" />
              Twitter
            </Button>
            <Button
              variant="outline"
              onClick={shareToWhatsApp}
              className="border-emerald-800/30 dark:border-[#D4AF37]/30"
              data-testid="passport-share-whatsapp"
            >
              <svg className="w-4 h-4 mr-2" viewBox="0 0 24 24" fill="currentColor">
                <path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z" />
              </svg>
              WhatsApp
            </Button>
            <Button
              variant="outline"
              onClick={shareToFacebook}
              className="border-emerald-800/30 dark:border-[#D4AF37]/30"
              data-testid="passport-share-facebook"
            >
              <svg className="w-4 h-4 mr-2" viewBox="0 0 24 24" fill="currentColor">
                <path d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z" />
              </svg>
              Facebook
            </Button>
            <Button
              variant="outline"
              onClick={copyLink}
              className="border-emerald-800/30 dark:border-[#D4AF37]/30"
              data-testid="passport-copy-link"
            >
              <Copy className="w-4 h-4 mr-2" />
              Copy Link
            </Button>
          </motion.div>
        </motion.div>

        {/* Stamps Grid */}
        <div className="mb-6">
          <h2 className="text-3xl font-light tracking-tight mb-2">
            Travel Stamps
          </h2>
          <p className="text-sm text-slate-600 dark:text-slate-400">
            Each stamp marks a place explored on this journey
          </p>
        </div>

        {passport.stamps.length === 0 ? (
          <Card className="p-12 text-center border-dashed">
            <Stamp className="w-16 h-16 mx-auto mb-4 text-slate-300 dark:text-slate-700" />
            <p className="text-slate-600 dark:text-slate-400">
              No stamps yet. The journey begins with a single step.
            </p>
          </Card>
        ) : (
          <div
            data-testid="passport-stamps-grid"
            className="grid gap-6 sm:grid-cols-2 lg:grid-cols-3"
          >
            {passport.stamps.map((stamp, index) => {
              const color = STAMP_COLORS[index % STAMP_COLORS.length];
              const visitedDate = new Date(stamp.visited_at);
              const dateStr = visitedDate.toLocaleDateString('en-US', {
                day: '2-digit',
                month: 'short',
                year: 'numeric',
              }).toUpperCase();

              return (
                <motion.div
                  key={stamp.id}
                  initial={{ opacity: 0, scale: 0.9, rotate: -3 }}
                  animate={{ opacity: 1, scale: 1, rotate: index % 2 === 0 ? -1 : 1 }}
                  transition={{ delay: index * 0.05, type: 'spring' }}
                  whileHover={{ scale: 1.03, rotate: 0 }}
                  data-testid={`passport-stamp-${index}`}
                  className="relative"
                >
                  <Card
                    className="relative overflow-hidden p-6 border-2"
                    style={{
                      borderColor: color.border,
                      backgroundColor: color.bg,
                    }}
                  >
                    {/* Perforated edge effect */}
                    <div
                      className="absolute inset-0 opacity-5 pointer-events-none"
                      style={{
                        backgroundImage: `repeating-linear-gradient(45deg, ${color.border} 0px, ${color.border} 2px, transparent 2px, transparent 8px)`,
                      }}
                    />

                    {/* Stamp header */}
                    <div className="flex items-start justify-between mb-4 relative z-10">
                      <div
                        className="text-[10px] uppercase tracking-widest font-bold"
                        style={{ color: color.text }}
                      >
                        VISITED
                      </div>
                      <div
                        className="text-[10px] uppercase tracking-widest font-bold"
                        style={{ color: color.text }}
                      >
                        #{String(passport.stamps.length - index).padStart(3, '0')}
                      </div>
                    </div>

                    {/* Photo thumbnail */}
                    {stamp.place_photo ? (
                      <div className="mb-4 rounded overflow-hidden h-32 relative z-10">
                        <img
                          src={stamp.place_photo}
                          alt={stamp.place_name}
                          onError={(e) => { e.target.style.display = 'none'; }}
                          className="w-full h-full object-cover"
                          style={{ filter: 'sepia(0.15) contrast(1.05)' }}
                        />
                      </div>
                    ) : (
                      <div
                        className="mb-4 rounded h-32 relative z-10 flex items-center justify-center"
                        style={{ backgroundColor: `${color.border}15` }}
                      >
                        <MapPin className="w-12 h-12" style={{ color: color.border, opacity: 0.3 }} />
                      </div>
                    )}

                    {/* Place name */}
                    <h3
                      className="text-xl font-medium mb-3 leading-tight relative z-10"
                      style={{
                        color: color.text,
                        fontFamily: "'Playfair Display', serif",
                      }}
                    >
                      {stamp.place_name}
                    </h3>

                    {/* Date and stamp icon */}
                    <div className="flex items-center justify-between pt-3 border-t relative z-10" style={{ borderColor: `${color.border}40` }}>
                      <div
                        className="text-xs tracking-widest font-mono"
                        style={{ color: color.text }}
                      >
                        {dateStr}
                      </div>
                      <div
                        className="w-8 h-8 rounded-full border-2 flex items-center justify-center"
                        style={{ borderColor: color.border }}
                      >
                        <MapPin className="w-4 h-4" style={{ color: color.border }} />
                      </div>
                    </div>
                  </Card>
                </motion.div>
              );
            })}
          </div>
        )}

        {/* Footer CTA for viewers */}
        <motion.div
          initial={{ opacity: 0 }}
          whileInView={{ opacity: 1 }}
          viewport={{ once: true }}
          className="mt-16 text-center py-12 border-t border-slate-200 dark:border-white/10"
        >
          <p className="text-lg text-slate-600 dark:text-slate-400 mb-4">
            Inspired? Start building your own travel legacy.
          </p>
          <Button
            onClick={() => navigate('/')}
            size="lg"
            className="bg-emerald-800 hover:bg-emerald-900 dark:bg-[#D4AF37] dark:hover:bg-[#C4A030] text-white dark:text-black"
            data-testid="passport-cta-button"
          >
            <Sparkles className="w-4 h-4 mr-2" />
            Explore PlaceQuest
          </Button>
        </motion.div>
      </div>
    </div>
  );
};
