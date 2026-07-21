import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import { MapPin, LogOut, Award, Heart, MapPinned, TrendingUp, X, Stamp } from 'lucide-react';
import { Button } from '@/components/ui/button';
import { Card } from '@/components/ui/card';
import { Progress } from '@/components/ui/progress';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import { ThemeToggle } from '@/components/ThemeToggle';
import { useAuth } from '@/context/AuthContext';
import { DASHBOARD } from '@/constants/testIds';
import { toast } from 'sonner';
import axios from 'axios';

const API_URL = process.env.REACT_APP_BACKEND_URL;

export const Dashboard = () => {
  const navigate = useNavigate();
  const { user, logout } = useAuth();
  const [progress, setProgress] = useState(null);
  const [visited, setVisited] = useState([]);
  const [wishlist, setWishlist] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      setLoading(true);
      const [progressRes, visitedRes, wishlistRes] = await Promise.all([
        axios.get(`${API_URL}/api/user/progress`, { withCredentials: true }),
        axios.get(`${API_URL}/api/user/visited`, { withCredentials: true }),
        axios.get(`${API_URL}/api/user/wishlist`, { withCredentials: true })
      ]);
      setProgress(progressRes.data);
      setVisited(visitedRes.data);
      setWishlist(wishlistRes.data);
    } catch (error) {
      console.error('Failed to fetch data:', error);
      toast.error('Failed to load dashboard data');
    } finally {
      setLoading(false);
    }
  };

  const handleLogout = async () => {
    await logout();
    navigate('/login');
    toast.success('Logged out successfully');
  };

  const removeFromVisited = async (placeId) => {
    try {
      await axios.delete(`${API_URL}/api/user/visited/${placeId}`, { withCredentials: true });
      toast.success('Removed from visited');
      fetchData();
    } catch (error) {
      toast.error('Failed to remove place');
    }
  };

  const removeFromWishlist = async (placeId) => {
    try {
      await axios.delete(`${API_URL}/api/user/wishlist/${placeId}`, { withCredentials: true });
      toast.success('Removed from wishlist');
      fetchData();
    } catch (error) {
      toast.error('Failed to remove place');
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-[#FDFBF7] dark:bg-[#0A0A0A]">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-emerald-800 dark:border-[#D4AF37]"></div>
      </div>
    );
  }

  const progressPercentage = progress ? (progress.visited_count / progress.next_milestone) * 100 : 0;

  return (
    <div className="min-h-screen bg-[#FDFBF7] dark:bg-[#0A0A0A]">
      {/* Header */}
      <header className="sticky top-0 z-50 glass border-b border-white/20">
        <div className="max-w-7xl mx-auto px-6 py-4 flex items-center justify-between">
          <div className="flex items-center gap-2 cursor-pointer" onClick={() => navigate('/')}>
            <MapPin className="w-8 h-8 text-emerald-800 dark:text-[#D4AF37]" />
            <span className="text-2xl font-light tracking-tight">PlaceQuest</span>
          </div>
          <Button
            variant="ghost"
            onClick={handleLogout}
            className="hover:bg-red-500/10 text-red-600 dark:text-red-400"
            data-testid="auth-logout-button"
          >
            <LogOut className="w-4 h-4 mr-2" />
            Logout
          </Button>
          <ThemeToggle />
        </div>
      </header>

      <div className="max-w-7xl mx-auto px-6 py-12">
        {/* Welcome Section */}
        <motion.div
          initial={{ y: 20, opacity: 0 }}
          animate={{ y: 0, opacity: 1 }}
          className="mb-12"
        >
          <div className="flex items-start justify-between">
            <div>
              <h1 className="text-4xl lg:text-5xl font-light tracking-tight mb-2">
                Welcome back, {user?.name}
              </h1>
              <p className="text-lg text-slate-600 dark:text-slate-400">
                Your exploration journey continues
              </p>
              <Button
                data-testid="dashboard-view-passport-button"
                onClick={() => navigate(`/passport/${user?.user_id}`)}
                variant="outline"
                className="mt-4 border-emerald-800/30 dark:border-[#D4AF37]/30 hover:bg-emerald-800/10 dark:hover:bg-[#D4AF37]/10"
              >
                <Stamp className="w-4 h-4 mr-2" />
                View My Travel Passport
              </Button>
            </div>
            {user?.picture && (
              <img
                src={user.picture}
                alt={user.name}
                className="w-16 h-16 rounded-full border-2 border-emerald-800 dark:border-[#D4AF37]"
              />
            )}
          </div>
        </motion.div>

        {/* Progress Card */}
        <motion.div
          initial={{ y: 20, opacity: 0 }}
          animate={{ y: 0, opacity: 1 }}
          transition={{ delay: 0.1 }}
        >
          <Card
            data-testid={DASHBOARD.progressCard}
            className="p-8 mb-8 bg-gradient-to-br from-emerald-800 to-emerald-900 dark:from-[#D4AF37] dark:to-[#C4A030] text-white dark:text-black border-0"
          >
            <div className="grid md:grid-cols-3 gap-8">
              <div className="md:col-span-2 space-y-4">
                <div className="flex items-center gap-3">
                  <Award className="w-8 h-8" />
                  <div>
                    <h2
                      data-testid={DASHBOARD.levelBadge}
                      className="text-2xl font-medium"
                    >
                      {progress?.level}
                    </h2>
                    <p className="text-sm opacity-90">
                      {progress?.visited_count} places explored
                    </p>
                  </div>
                </div>
                <div className="space-y-2">
                  <div className="flex justify-between text-sm">
                    <span>Progress to next level</span>
                    <span className="font-medium">
                      {progress?.visited_count} / {progress?.next_milestone}
                    </span>
                  </div>
                  <Progress value={progressPercentage} className="h-2" />
                </div>
              </div>
              <div className="grid grid-cols-2 gap-4">
                <div className="bg-white/10 dark:bg-black/10 rounded-lg p-4 text-center">
                  <MapPinned className="w-6 h-6 mx-auto mb-2" />
                  <div className="text-2xl font-medium">{progress?.visited_count}</div>
                  <div className="text-xs opacity-90">Visited</div>
                </div>
                <div className="bg-white/10 dark:bg-black/10 rounded-lg p-4 text-center">
                  <Heart className="w-6 h-6 mx-auto mb-2" />
                  <div className="text-2xl font-medium">{progress?.wishlist_count}</div>
                  <div className="text-xs opacity-90">Wishlist</div>
                </div>
              </div>
            </div>
          </Card>
        </motion.div>

        {/* Places Tabs */}
        <motion.div
          initial={{ y: 20, opacity: 0 }}
          animate={{ y: 0, opacity: 1 }}
          transition={{ delay: 0.2 }}
        >
          <Tabs defaultValue="visited" className="w-full">
            <TabsList className="grid w-full max-w-md grid-cols-2 mb-6">
              <TabsTrigger value="visited">Visited Places</TabsTrigger>
              <TabsTrigger value="wishlist">Wishlist</TabsTrigger>
            </TabsList>

            <TabsContent value="visited">
              <div data-testid={DASHBOARD.visitedList} className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
                {visited.length === 0 ? (
                  <div className="col-span-full text-center py-12">
                    <MapPinned className="w-16 h-16 mx-auto mb-4 text-slate-300 dark:text-slate-700" />
                    <p className="text-slate-600 dark:text-slate-400">
                      No places visited yet. Start exploring!
                    </p>
                  </div>
                ) : (
                  visited.map((place) => (
                    <Card key={place.id} className="overflow-hidden hover-lift group">
                      <div className="relative h-48">
                        <img
                          src={place.place_photo || 'https://images.pexels.com/photos/16497359/pexels-photo-16497359.jpeg?auto=compress&cs=tinysrgb&dpr=2&h=400&w=600'}
                          alt={place.place_name}
                          className="w-full h-full object-cover"
                        />
                        <button
                          onClick={() => removeFromVisited(place.place_id)}
                          className="absolute top-2 right-2 p-2 rounded-full bg-white/90 dark:bg-black/90 hover:bg-red-500 hover:text-white transition-colors opacity-0 group-hover:opacity-100"
                        >
                          <X className="w-4 h-4" />
                        </button>
                      </div>
                      <div className="p-4">
                        <h3 className="font-medium mb-1">{place.place_name}</h3>
                        <p className="text-sm text-slate-500 dark:text-slate-400">
                          Visited {new Date(place.visited_at).toLocaleDateString()}
                        </p>
                      </div>
                    </Card>
                  ))
                )}
              </div>
            </TabsContent>

            <TabsContent value="wishlist">
              <div data-testid={DASHBOARD.wishlistList} className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
                {wishlist.length === 0 ? (
                  <div className="col-span-full text-center py-12">
                    <Heart className="w-16 h-16 mx-auto mb-4 text-slate-300 dark:text-slate-700" />
                    <p className="text-slate-600 dark:text-slate-400">
                      No places in wishlist. Add places you'd like to visit!
                    </p>
                  </div>
                ) : (
                  wishlist.map((place) => (
                    <Card key={place.id} className="overflow-hidden hover-lift group">
                      <div className="relative h-48">
                        <img
                          src={place.place_photo || 'https://images.pexels.com/photos/16497359/pexels-photo-16497359.jpeg?auto=compress&cs=tinysrgb&dpr=2&h=400&w=600'}
                          alt={place.place_name}
                          className="w-full h-full object-cover"
                        />
                        <button
                          onClick={() => removeFromWishlist(place.place_id)}
                          className="absolute top-2 right-2 p-2 rounded-full bg-white/90 dark:bg-black/90 hover:bg-red-500 hover:text-white transition-colors opacity-0 group-hover:opacity-100"
                        >
                          <X className="w-4 h-4" />
                        </button>
                      </div>
                      <div className="p-4">
                        <h3 className="font-medium mb-1">{place.place_name}</h3>
                        <p className="text-sm text-slate-500 dark:text-slate-400">
                          Added {new Date(place.added_at).toLocaleDateString()}
                        </p>
                      </div>
                    </Card>
                  ))
                )}
              </div>
            </TabsContent>
          </Tabs>
        </motion.div>
      </div>
    </div>
  );
};