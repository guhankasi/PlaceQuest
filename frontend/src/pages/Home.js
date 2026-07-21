import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import { MapPin, Search, TrendingUp, Award, Compass } from 'lucide-react';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { ThemeToggle } from '@/components/ThemeToggle';
import { useAuth } from '@/context/AuthContext';
import { SEARCH, HOME } from '@/constants/testIds';
import axios from 'axios';

const API_URL = process.env.REACT_APP_BACKEND_URL;

export const Home = () => {
  const navigate = useNavigate();
  const { user } = useAuth();
  const [searchQuery, setSearchQuery] = useState('');
  const [suggestions, setSuggestions] = useState([]);
  const [sessionToken, setSessionToken] = useState('');
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    // Get session token for Places API
    axios.get(`${API_URL}/api/places/session-token`)
      .then(res => setSessionToken(res.data.sessionToken))
      .catch(err => console.error('Session token error:', err));
  }, []);

  useEffect(() => {
    if (!searchQuery || !sessionToken) {
      setSuggestions([]);
      return;
    }

    const timer = setTimeout(async () => {
      setLoading(true);
      try {
        const response = await axios.get(
          `${API_URL}/api/places/autocomplete?q=${encodeURIComponent(searchQuery)}&sessionToken=${sessionToken}`
        );
        setSuggestions(response.data.suggestions || []);
      } catch (error) {
        console.error('Autocomplete error:', error);
      } finally {
        setLoading(false);
      }
    }, 300);

    return () => clearTimeout(timer);
  }, [searchQuery, sessionToken]);

  const handleSelectPlace = async (suggestion) => {
    const placeId = suggestion.placePrediction.place;
    navigate(`/place/${placeId}?sessionToken=${sessionToken}`);
    setSearchQuery('');
    setSuggestions([]);
  };

  return (
    <div className="min-h-screen bg-[#FDFBF7] dark:bg-[#0A0A0A]">
      {/* Header */}
      <motion.header
        initial={{ y: -20, opacity: 0 }}
        animate={{ y: 0, opacity: 1 }}
        className="fixed top-0 left-0 right-0 z-50 glass border-b border-white/20"
      >
        <div className="max-w-7xl mx-auto px-6 py-4 flex items-center justify-between">
          <div className="flex items-center gap-2">
            <MapPin className="w-8 h-8 text-emerald-800 dark:text-[#D4AF37]" />
            <span className="text-2xl font-light tracking-tight">PlaceQuest</span>
          </div>
          <div className="flex items-center gap-4">
            <ThemeToggle />
            {user ? (
              <>
                <Button
                  variant="ghost"
                  onClick={() => navigate('/dashboard')}
                  className="hover:bg-emerald-800/10 dark:hover:bg-[#D4AF37]/10"
                >
                  Dashboard
                </Button>
                <div className="w-8 h-8 rounded-full bg-emerald-800 dark:bg-[#D4AF37] flex items-center justify-center text-white dark:text-black font-medium">
                  {user.name?.[0]?.toUpperCase()}
                </div>
              </>
            ) : (
              <Button
                onClick={() => navigate('/login')}
                className="bg-emerald-800 hover:bg-emerald-900 dark:bg-[#D4AF37] dark:hover:bg-[#C4A030] text-white dark:text-black"
              >
                Sign In
              </Button>
            )}
          </div>
        </div>
      </motion.header>

      {/* Hero Section */}
      <section className="pt-32 pb-20 px-6">
        <div className="max-w-4xl mx-auto text-center space-y-8">
          <motion.div
            initial={{ y: 30, opacity: 0 }}
            animate={{ y: 0, opacity: 1 }}
            transition={{ delay: 0.1 }}
          >
            <h1
              data-testid={HOME.heroTitle}
              className="text-5xl sm:text-6xl lg:text-7xl font-light tracking-tight mb-6 text-balance"
            >
              Explore the World's
              <br />
              <span className="text-emerald-800 dark:text-[#D4AF37]">Most Beautiful</span> Places
            </h1>
            <p className="text-lg text-slate-600 dark:text-slate-400 leading-relaxed max-w-2xl mx-auto">
              Your premium companion for discovering architectural wonders, hidden gems, and unforgettable experiences
            </p>
          </motion.div>

          {/* Search Bar */}
          <motion.div
            data-testid={HOME.searchSection}
            initial={{ y: 30, opacity: 0 }}
            animate={{ y: 0, opacity: 1 }}
            transition={{ delay: 0.2 }}
            className="relative max-w-2xl mx-auto"
          >
            <div className="relative">
              <Search className="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-slate-400" />
              <Input
                data-testid={SEARCH.input}
                type="text"
                placeholder="Search for destinations... (e.g., Taj Mahal, Chennai)"
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                className="pl-12 pr-4 h-14 text-lg border-slate-200 dark:border-white/10 focus:border-emerald-800 dark:focus:border-[#D4AF37] bg-white/50 dark:bg-black/50 backdrop-blur-xl"
              />
            </div>

            {/* Autocomplete Dropdown */}
            {suggestions.length > 0 && (
              <motion.div
                initial={{ opacity: 0, y: -10 }}
                animate={{ opacity: 1, y: 0 }}
                className="absolute top-full mt-2 w-full glass rounded-lg shadow-xl overflow-hidden z-50"
              >
                {suggestions.map((suggestion, index) => (
                  <button
                    key={index}
                    data-testid={`${SEARCH.autocompleteItem}-${index}`}
                    onClick={() => handleSelectPlace(suggestion)}
                    className="w-full px-4 py-3 text-left hover:bg-emerald-800/10 dark:hover:bg-[#D4AF37]/10 transition-colors border-b border-white/10 last:border-0"
                  >
                    <div className="flex items-center gap-3">
                      <MapPin className="w-4 h-4 text-emerald-800 dark:text-[#D4AF37] flex-shrink-0" />
                      <span className="text-sm">
                        {suggestion.placePrediction?.text?.text}
                      </span>
                    </div>
                  </button>
                ))}
              </motion.div>
            )}
          </motion.div>
        </div>
      </section>

      {/* Features Section */}
      <section className="py-20 px-6 bg-[#F4F1EB] dark:bg-[#141414]">
        <div className="max-w-6xl mx-auto">
          <div className="grid md:grid-cols-3 gap-8">
            <motion.div
              initial={{ y: 30, opacity: 0 }}
              whileInView={{ y: 0, opacity: 1 }}
              viewport={{ once: true }}
              transition={{ delay: 0.1 }}
              className="text-center space-y-4 p-8 rounded-xl hover-lift bg-white/50 dark:bg-black/50 backdrop-blur-xl"
            >
              <div className="w-16 h-16 mx-auto rounded-full bg-emerald-800/10 dark:bg-[#D4AF37]/10 flex items-center justify-center">
                <Compass className="w-8 h-8 text-emerald-800 dark:text-[#D4AF37]" />
              </div>
              <h3 className="text-xl font-medium">Discover</h3>
              <p className="text-slate-600 dark:text-slate-400 leading-relaxed">
                Search and explore destinations worldwide with detailed information and AI-powered insights
              </p>
            </motion.div>

            <motion.div
              initial={{ y: 30, opacity: 0 }}
              whileInView={{ y: 0, opacity: 1 }}
              viewport={{ once: true }}
              transition={{ delay: 0.2 }}
              className="text-center space-y-4 p-8 rounded-xl hover-lift bg-white/50 dark:bg-black/50 backdrop-blur-xl"
            >
              <div className="w-16 h-16 mx-auto rounded-full bg-emerald-800/10 dark:bg-[#D4AF37]/10 flex items-center justify-center">
                <TrendingUp className="w-8 h-8 text-emerald-800 dark:text-[#D4AF37]" />
              </div>
              <h3 className="text-xl font-medium">Track Progress</h3>
              <p className="text-slate-600 dark:text-slate-400 leading-relaxed">
                Mark places as visited and watch your exploration level grow from Novice to Master Traveler
              </p>
            </motion.div>

            <motion.div
              initial={{ y: 30, opacity: 0 }}
              whileInView={{ y: 0, opacity: 1 }}
              viewport={{ once: true }}
              transition={{ delay: 0.3 }}
              className="text-center space-y-4 p-8 rounded-xl hover-lift bg-white/50 dark:bg-black/50 backdrop-blur-xl"
            >
              <div className="w-16 h-16 mx-auto rounded-full bg-emerald-800/10 dark:bg-[#D4AF37]/10 flex items-center justify-center">
                <Award className="w-8 h-8 text-emerald-800 dark:text-[#D4AF37]" />
              </div>
              <h3 className="text-xl font-medium">Curate Wishlist</h3>
              <p className="text-slate-600 dark:text-slate-400 leading-relaxed">
                Save places you want to visit and create your personalized travel bucket list
              </p>
            </motion.div>
          </div>
        </div>
      </section>
    </div>
  );
};