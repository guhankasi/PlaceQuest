import { useState, useEffect } from 'react';
import { useParams, useSearchParams, useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import { MapPin, Star, Phone, Globe, Heart, Check, MapPinned, ArrowLeft, Navigation } from 'lucide-react';
import { Button } from '@/components/ui/button';
import { Card } from '@/components/ui/card';
import { Accordion, AccordionContent, AccordionItem, AccordionTrigger } from '@/components/ui/accordion';
import { ThemeToggle } from '@/components/ThemeToggle';
import { useAuth } from '@/context/AuthContext';
import { PLACE } from '@/constants/testIds';
import { toast } from 'sonner';
import axios from 'axios';
import { MapContainer, TileLayer, Marker, Popup } from 'react-leaflet';
import 'leaflet/dist/leaflet.css';
import L from 'leaflet';

// Fix Leaflet default marker icon
delete L.Icon.Default.prototype._getIconUrl;
L.Icon.Default.mergeOptions({
  iconRetinaUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.7.1/images/marker-icon-2x.png',
  iconUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.7.1/images/marker-icon.png',
  shadowUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.7.1/images/marker-shadow.png',
});

const API_URL = process.env.REACT_APP_BACKEND_URL;

export const PlaceDetails = () => {
  const { placeId } = useParams();
  const [searchParams] = useSearchParams();
  const navigate = useNavigate();
  const { user } = useAuth();
  
  const [place, setPlace] = useState(null);
  const [aiContent, setAiContent] = useState(null);
  const [nearby, setNearby] = useState([]);
  const [photoUrl, setPhotoUrl] = useState(null);
  const [loading, setLoading] = useState(true);
  const [isVisited, setIsVisited] = useState(false);
  const [isWishlisted, setIsWishlisted] = useState(false);

  const sessionToken = searchParams.get('sessionToken');

  useEffect(() => {
    if (placeId) {
      // Generate a session token if not present
      if (!sessionToken) {
        axios.get(`${API_URL}/api/places/session-token`).then(res => {
          window.history.replaceState({}, '', `${window.location.pathname}?sessionToken=${res.data.sessionToken}`);
          window.location.reload();
        });
      } else {
        fetchPlaceDetails();
      }
    }
  }, [placeId, sessionToken]);

  const fetchPlaceDetails = async () => {
    try {
      setLoading(true);
      
      // Fetch place details FIRST (blocking - core content)
      const placeRes = await axios.get(
        `${API_URL}/api/places/${placeId}?sessionToken=${sessionToken}`
      );
      setPlace(placeRes.data);
      setLoading(false); // Release UI as soon as core data is loaded

      // Fetch photo (non-blocking)
      if (placeRes.data.photos && placeRes.data.photos.length > 0) {
        axios.get(
          `${API_URL}/api/places/photo/${placeRes.data.photos[0].name}`
        ).then(res => setPhotoUrl(res.data.photoUrl)).catch(err => console.error('Photo error:', err));
      }

      // Fetch AI content (non-blocking - slow LLM call)
      axios.get(
        `${API_URL}/api/places/${placeId}/ai-content?place_name=${encodeURIComponent(placeRes.data.displayName?.text || 'this place')}`
      ).then(res => setAiContent(res.data.content)).catch(err => console.error('AI error:', err));

      // Fetch nearby places (non-blocking)
      if (placeRes.data.location) {
        axios.get(
          `${API_URL}/api/places/${placeId}/nearby?lat=${placeRes.data.location.latitude}&lng=${placeRes.data.location.longitude}`
        ).then(res => setNearby(res.data.places || [])).catch(err => console.error('Nearby error:', err));
      }

      // Check if already visited/wishlisted
      try {
        const [visitedRes, wishlistRes] = await Promise.all([
          axios.get(`${API_URL}/api/user/visited`, { withCredentials: true }),
          axios.get(`${API_URL}/api/user/wishlist`, { withCredentials: true })
        ]);
        setIsVisited(visitedRes.data.some(v => v.place_id === placeId));
        setIsWishlisted(wishlistRes.data.some(w => w.place_id === placeId));
      } catch (err) {
        // 401 means user is not logged in - this is expected for public place views
        if (err?.response?.status && err.response.status !== 401) {
          console.warn('Failed to fetch visited/wishlist state:', err);
        }
      }
    } catch (error) {
      console.error('Failed to fetch place details:', error);
      toast.error('Failed to load place details');
      setLoading(false);
    }
  };

  const markAsVisited = async () => {
    if (!user) {
      toast.error('Please login to mark places as visited');
      navigate('/login');
      return;
    }

    try {
      await axios.post(
        `${API_URL}/api/user/visited`,
        {
          place_id: placeId,
          place_name: place.displayName?.text || 'Unknown',
          place_photo: photoUrl
        },
        { withCredentials: true }
      );
      setIsVisited(true);
      setIsWishlisted(false);
      toast.success('Marked as visited!');
    } catch (error) {
      toast.error('Failed to mark as visited');
    }
  };

  const addToWishlist = async () => {
    if (!user) {
      toast.error('Please login to add to wishlist');
      navigate('/login');
      return;
    }

    try {
      await axios.post(
        `${API_URL}/api/user/wishlist`,
        {
          place_id: placeId,
          place_name: place.displayName?.text || 'Unknown',
          place_photo: photoUrl
        },
        { withCredentials: true }
      );
      setIsWishlisted(true);
      toast.success('Added to wishlist!');
    } catch (error) {
      toast.error('Failed to add to wishlist');
    }
  };

  const parseFAQs = (content) => {
    if (!content) return [];
    const lines = content.split('\n');
    const faqs = [];
    let currentQ = '';
    let currentA = '';

    for (const line of lines) {
      if (line.startsWith('Q:')) {
        if (currentQ && currentA) {
          faqs.push({ q: currentQ, a: currentA });
        }
        currentQ = line.replace('Q:', '').trim();
        currentA = '';
      } else if (line.startsWith('A:')) {
        currentA = line.replace('A:', '').trim();
      } else if (currentA) {
        currentA += ' ' + line.trim();
      }
    }
    if (currentQ && currentA) {
      faqs.push({ q: currentQ, a: currentA });
    }
    return faqs;
  };

  const parseActivities = (content) => {
    if (!content) return [];
    const lines = content.split('\n');
    const activities = [];
    
    for (const line of lines) {
      if (line.trim().startsWith('-')) {
        const parts = line.replace('-', '').split('|');
        if (parts.length === 2) {
          activities.push({
            name: parts[0].trim(),
            cost: parts[1].trim()
          });
        }
      }
    }
    return activities;
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-[#FDFBF7] dark:bg-[#0A0A0A]">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-emerald-800 dark:border-[#D4AF37]"></div>
      </div>
    );
  }

  if (!place) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-[#FDFBF7] dark:bg-[#0A0A0A]">
        <div className="text-center">
          <p className="text-xl text-slate-600 dark:text-slate-400">Place not found</p>
          <Button onClick={() => navigate('/')} className="mt-4">
            Go Home
          </Button>
        </div>
      </div>
    );
  }

  const faqs = parseFAQs(aiContent);
  const activities = parseActivities(aiContent);

  return (
    <div className="min-h-screen bg-[#FDFBF7] dark:bg-[#0A0A0A]">
      {/* Header */}
      <header className="sticky top-0 z-50 glass border-b border-white/20">
        <div className="max-w-7xl mx-auto px-6 py-4 flex items-center justify-between">
          <Button
            variant="ghost"
            onClick={() => navigate(-1)}
            className="hover:bg-emerald-800/10 dark:hover:bg-[#D4AF37]/10"
          >
            <ArrowLeft className="w-4 h-4 mr-2" />
            Back
          </Button>
          <div className="flex items-center gap-2 cursor-pointer" onClick={() => navigate('/')}>
            <MapPin className="w-8 h-8 text-emerald-800 dark:text-[#D4AF37]" />
            <span className="text-2xl font-light tracking-tight">PlaceQuest</span>
          </div>
          {user && (
            <Button
              variant="ghost"
              onClick={() => navigate('/dashboard')}
              className="hover:bg-emerald-800/10 dark:hover:bg-[#D4AF37]/10"
            >
              Dashboard
            </Button>
          )}
          <ThemeToggle />
        </div>
      </header>

      {/* Hero Section */}
      <div className="relative h-[60vh] overflow-hidden bg-gradient-to-br from-slate-800 via-slate-900 to-emerald-950 dark:from-slate-900 dark:via-black dark:to-[#1a1400]">
        {photoUrl ? (
          <motion.img
            data-testid={PLACE.heroImage}
            initial={{ scale: 1.1, opacity: 0 }}
            animate={{ scale: 1, opacity: 1 }}
            src={photoUrl}
            alt={place.displayName?.text}
            onError={(e) => { e.target.style.display = 'none'; }}
            className="w-full h-full object-cover"
          />
        ) : (
          <div data-testid={PLACE.heroImage} className="w-full h-full flex items-center justify-center">
            <MapPin className="w-32 h-32 text-white/10" strokeWidth={1} />
          </div>
        )}
        <div className="absolute inset-0 bg-gradient-to-t from-black/70 via-black/20 to-transparent" />
        <div className="absolute bottom-0 left-0 right-0 p-8 text-white">
          <div className="max-w-7xl mx-auto">
            <h1
              data-testid={PLACE.title}
              className="text-4xl lg:text-6xl font-light tracking-tight mb-4"
            >
              {place.displayName?.text}
            </h1>
            <div className="flex items-center gap-6 flex-wrap">
              <div data-testid={PLACE.rating} className="flex items-center gap-2">
                <Star className="w-5 h-5 fill-yellow-400 text-yellow-400" />
                <span className="text-lg font-medium">
                  {place.rating || 'N/A'} ({place.userRatingCount?.toLocaleString() || 0} reviews)
                </span>
              </div>
              {place.formattedAddress && (
                <div className="flex items-center gap-2">
                  <MapPin className="w-5 h-5" />
                  <span>{place.formattedAddress}</span>
                </div>
              )}
            </div>
          </div>
        </div>
      </div>

      {/* Main Content */}
      <div className="max-w-7xl mx-auto px-6 py-12">
        <div className="grid lg:grid-cols-12 gap-8">
          {/* Left Column */}
          <div className="lg:col-span-8 space-y-8">
            {/* Description */}
            {(place.editorialSummary?.text || aiContent) && (
              <motion.div
                initial={{ y: 20, opacity: 0 }}
                animate={{ y: 0, opacity: 1 }}
                transition={{ delay: 0.1 }}
              >
                <Card data-testid={PLACE.description} className="p-6">
                  <h2 className="text-2xl font-medium mb-4">About This Place</h2>
                  <p className="text-slate-600 dark:text-slate-400 leading-relaxed">
                    {place.editorialSummary?.text || aiContent?.split('\n\n')[0]}
                  </p>
                </Card>
              </motion.div>
            )}

            {/* Map */}
            {place.location && (
              <motion.div
                initial={{ y: 20, opacity: 0 }}
                animate={{ y: 0, opacity: 1 }}
                transition={{ delay: 0.2 }}
              >
                <Card data-testid={PLACE.map} className="p-6">
                  <div className="flex items-center justify-between mb-4">
                    <h2 className="text-2xl font-medium">Location</h2>
                    <Button
                      size="sm"
                      onClick={() => window.open(`https://www.google.com/maps/search/?api=1&query=${place.location.latitude},${place.location.longitude}`, '_blank')}
                      className="bg-emerald-800 hover:bg-emerald-900 dark:bg-[#D4AF37] dark:hover:bg-[#C4A030] text-white dark:text-black"
                    >
                      <Navigation className="w-4 h-4 mr-2" />
                      Get Directions
                    </Button>
                  </div>
                  <div className="h-[400px] rounded-lg overflow-hidden">
                    <MapContainer
                      center={[place.location.latitude, place.location.longitude]}
                      zoom={15}
                      style={{ height: '100%', width: '100%' }}
                    >
                      <TileLayer
                        url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
                        attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'
                      />
                      <Marker position={[place.location.latitude, place.location.longitude]}>
                        <Popup>{place.displayName?.text}</Popup>
                      </Marker>
                    </MapContainer>
                  </div>
                </Card>
              </motion.div>
            )}

            {/* FAQs */}
            {faqs.length > 0 && (
              <motion.div
                initial={{ y: 20, opacity: 0 }}
                animate={{ y: 0, opacity: 1 }}
                transition={{ delay: 0.3 }}
              >
                <Card data-testid={PLACE.faqAccordion} className="p-6">
                  <h2 className="text-2xl font-medium mb-4">Frequently Asked Questions</h2>
                  <Accordion type="single" collapsible className="w-full">
                    {faqs.map((faq, index) => (
                      <AccordionItem key={index} value={`item-${index}`}>
                        <AccordionTrigger className="text-left">
                          {faq.q}
                        </AccordionTrigger>
                        <AccordionContent className="text-slate-600 dark:text-slate-400">
                          {faq.a}
                        </AccordionContent>
                      </AccordionItem>
                    ))}
                  </Accordion>
                </Card>
              </motion.div>
            )}
          </div>

          {/* Right Column - Sticky */}
          <div className="lg:col-span-4 space-y-6">
            {/* Action Buttons */}
            <motion.div
              initial={{ y: 20, opacity: 0 }}
              animate={{ y: 0, opacity: 1 }}
              transition={{ delay: 0.1 }}
              className="space-y-4"
            >
              <Button
                data-testid={PLACE.visitedButton}
                onClick={markAsVisited}
                disabled={isVisited}
                className="w-full h-12 bg-emerald-800 hover:bg-emerald-900 dark:bg-[#D4AF37] dark:hover:bg-[#C4A030] text-white dark:text-black disabled:opacity-50"
              >
                {isVisited ? (
                  <>
                    <Check className="w-5 h-5 mr-2" />
                    Marked as Visited
                  </>
                ) : (
                  <>
                    <MapPinned className="w-5 h-5 mr-2" />
                    Mark as Visited
                  </>
                )}
              </Button>

              <Button
                data-testid={PLACE.wishlistButton}
                onClick={addToWishlist}
                disabled={isWishlisted}
                variant="outline"
                className="w-full h-12 border-emerald-800 dark:border-[#D4AF37] hover:bg-emerald-800/10 dark:hover:bg-[#D4AF37]/10 disabled:opacity-50"
              >
                {isWishlisted ? (
                  <>
                    <Check className="w-5 h-5 mr-2" />
                    In Wishlist
                  </>
                ) : (
                  <>
                    <Heart className="w-5 h-5 mr-2" />
                    Add to Wishlist
                  </>
                )}
              </Button>
            </motion.div>

            {/* Costs & Activities */}
            {activities.length > 0 && (
              <motion.div
                initial={{ y: 20, opacity: 0 }}
                animate={{ y: 0, opacity: 1 }}
                transition={{ delay: 0.2 }}
              >
                <Card data-testid={PLACE.costsCard} className="p-6">
                  <h3 className="text-xl font-medium mb-4">What To Do & Costs</h3>
                  <div className="space-y-3">
                    {activities.map((activity, index) => (
                      <div
                        key={index}
                        className="flex justify-between items-start py-2 border-b border-slate-200 dark:border-white/10 last:border-0"
                      >
                        <span className="text-sm">{activity.name}</span>
                        <span className="text-sm font-medium text-emerald-800 dark:text-[#D4AF37]">
                          {activity.cost}
                        </span>
                      </div>
                    ))}
                  </div>
                </Card>
              </motion.div>
            )}

            {/* Contact Info */}
            <Card className="p-6">
              <h3 className="text-xl font-medium mb-4">Contact Information</h3>
              <div className="space-y-3">
                {place.internationalPhoneNumber && (
                  <div className="flex items-center gap-3">
                    <Phone className="w-5 h-5 text-emerald-800 dark:text-[#D4AF37]" />
                    <span className="text-sm">{place.internationalPhoneNumber}</span>
                  </div>
                )}
                {place.websiteUri && (
                  <a
                    href={place.websiteUri}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="flex items-center gap-3 hover:text-emerald-800 dark:hover:text-[#D4AF37] transition-colors"
                  >
                    <Globe className="w-5 h-5 text-emerald-800 dark:text-[#D4AF37]" />
                    <span className="text-sm">Visit Website</span>
                  </a>
                )}
              </div>
            </Card>
          </div>
        </div>

        {/* Nearby Attractions */}
        {nearby.length > 0 && (
          <motion.div
            initial={{ y: 20, opacity: 0 }}
            whileInView={{ y: 0, opacity: 1 }}
            viewport={{ once: true }}
            className="mt-12"
          >
            <h2
              data-testid={PLACE.nearbySection}
              className="text-3xl font-light tracking-tight mb-6"
            >
              Nearby Attractions
            </h2>
            <div className="flex gap-6 overflow-x-auto pb-4 snap-x snap-mandatory scrollbar-hide">
              {nearby.slice(0, 10).map((nearbyPlace, index) => (
                <Card
                  key={index}
                  className="flex-shrink-0 w-72 overflow-hidden hover-lift snap-start cursor-pointer"
                  onClick={() => {
                    // Navigate to new place (would need new session token)
                    toast('Create new session to view this place');
                  }}
                >
                  <div className="h-48 bg-slate-200 dark:bg-slate-800">
                    {nearbyPlace.photos?.[0] && (
                      <img
                        src={`https://images.pexels.com/photos/16497359/pexels-photo-16497359.jpeg?auto=compress&cs=tinysrgb&dpr=2&h=400&w=600`}
                        alt={nearbyPlace.displayName?.text}
                        className="w-full h-full object-cover"
                      />
                    )}
                  </div>
                  <div className="p-4">
                    <h3 className="font-medium mb-2">{nearbyPlace.displayName?.text}</h3>
                    {nearbyPlace.rating && (
                      <div className="flex items-center gap-2 text-sm">
                        <Star className="w-4 h-4 fill-yellow-400 text-yellow-400" />
                        <span>{nearbyPlace.rating}</span>
                      </div>
                    )}
                  </div>
                </Card>
              ))}
            </div>
          </motion.div>
        )}
      </div>
    </div>
  );
};
