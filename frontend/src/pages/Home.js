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
  const [featured, setFeatured] = useState([]);
  const [categories, setCategories] = useState([]);

  useEffect(() => {
    // Get session token and featured places
    axios.get(`${API_URL}/api/places/session-token`)
      .then(res => setSessionToken(res.data.sessionToken))
      .catch(err => console.error('Session token error:', err));

    axios.get(`${API_URL}/api/places/featured?limit=12`)
      .then(res => setFeatured(res.data.places || []))
      .catch(err => console.error('Featured error:', err));

    axios.get(`${API_URL}/api/places/categories`)
      .then(res => setCategories(res.data.categories || []))
      .catch(err => console.error('Categories error:', err));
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
              Discover
              <span className="text-emerald-800 dark:text-[#D4AF37]"> Incredible India</span>
              <br />
              One Place at a Time
            </h1>
            <p className="text-lg text-slate-600 dark:text-slate-400 leading-relaxed max-w-2xl mx-auto">
              Your premium companion for exploring {featured.length > 0 ? '100+' : ''} handpicked destinations across India — from Himalayan monasteries to coastal palaces, ancient temples to modern marvels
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

      {/* Featured Destinations Section */}
      {featured.length > 0 && (
        <section className="py-16 px-6 bg-[#F4F1EB] dark:bg-[#141414]" data-testid="home-featured-section">
          <div className="max-w-7xl mx-auto">
            <div className="mb-10 flex items-end justify-between flex-wrap gap-4">
              <div>
                <p className="text-xs uppercase tracking-[0.3em] text-emerald-800 dark:text-[#D4AF37] mb-2">Handpicked</p>
                <h2 className="text-3xl sm:text-4xl font-light tracking-tight">Featured Destinations</h2>
                <p className="text-slate-600 dark:text-slate-400 mt-2">Iconic places every traveler in India should experience</p>
              </div>
              {categories.length > 0 && (
                <div className="flex flex-wrap gap-2">
                  {categories.slice(0, 6).map(cat => (
                    <span
                      key={cat.name}
                      data-testid={`home-category-${cat.name.toLowerCase().replace(/\s|\//g, '-')}`}
                      className="px-3 py-1 rounded-full text-xs bg-white dark:bg-black/40 border border-emerald-800/20 dark:border-[#D4AF37]/20 text-slate-700 dark:text-slate-300"
                    >
                      {cat.name} · {cat.count}
                    </span>
                  ))}
                </div>
              )}
            </div>

            <div className="grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
              {featured.map((place, index) => (
                <motion.button
                  key={place.id}
                  initial={{ opacity: 0, y: 20 }}
                  whileInView={{ opacity: 1, y: 0 }}
                  viewport={{ once: true }}
                  transition={{ delay: index * 0.05 }}
                  onClick={() => navigate(`/place/${place.id}?sessionToken=${sessionToken}`)}
                  data-testid={`home-featured-place-${index}`}
                  className="group text-left rounded-xl overflow-hidden bg-white dark:bg-black/40 border border-slate-200 dark:border-white/10 hover-lift"
                >
                  <div className="relative h-52 overflow-hidden">
                    <img
                      src={place.image}
                      alt={place.name}
                      onError={(e) => { e.target.src = 'https://images.pexels.com/photos/16497359/pexels-photo-16497359.jpeg?auto=compress&cs=tinysrgb&w=940'; }}
                      className="w-full h-full object-cover transition-transform duration-700 group-hover:scale-110"
                    />
                    <div className="absolute inset-0 bg-gradient-to-t from-black/60 via-transparent to-transparent" />
                    <div className="absolute top-3 right-3 px-2 py-1 rounded-full bg-white/90 dark:bg-black/70 backdrop-blur-md text-xs font-medium">
                      ★ {place.rating}
                    </div>
                    <div className="absolute bottom-3 left-3 px-2 py-1 rounded bg-emerald-800/90 dark:bg-[#D4AF37]/90 backdrop-blur-md text-xs text-white dark:text-black font-medium">
                      {place.category}
                    </div>
                  </div>
                  <div className="p-5">
                    <h3 className="text-lg font-medium mb-1">{place.name}</h3>
                    <p className="text-sm text-slate-500 dark:text-slate-400 flex items-center gap-1">
                      <MapPin className="w-3 h-3" />
                      {place.city}, {place.state}
                    </p>
                  </div>
                </motion.button>
              ))}
            </div>
          </div>
        </section>
      )}

      {/* Features Section */}
      <section className="py-20 px-6 bg-[#FDFBF7] dark:bg-[#0A0A0A]">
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
                Search and explore 100+ handpicked Indian destinations with accurate details and AI-powered insights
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