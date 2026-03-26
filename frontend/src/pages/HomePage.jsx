import React, { useState, useEffect } from 'react';
import { RefreshCw } from 'lucide-react';
import Sidebar from '../components/Layout/Sidebar';
import NewsCard from '../components/News/NewsCard';
import { newsAPI } from '../services/api';
import { CATEGORIES } from '../utils/constants';

function HomePage() {
  const [activeCategory, setActiveCategory] = useState('general');
  const [news, setNews] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchNews();
  }, [activeCategory]);

  const fetchNews = async () => {
    setLoading(true);
    try {
      if (activeCategory === 'general') {
        // Fetch all categories for "My Feed"
        const data = await newsAPI.getFeed();
        const allNews = [];
        Object.values(data.categories).forEach(categoryNews => {
          allNews.push(...categoryNews);
        });
        setNews(allNews.slice(0, 30)); // Show first 30 articles
      } else {
        // Fetch specific category
        const data = await newsAPI.getNewsByCategory(activeCategory);
        setNews(data.news);
      }
    } catch (error) {
      console.error('Error fetching news:', error);
      setNews([]);
    } finally {
      setLoading(false);
    }
  };

  const categoryLabel = activeCategory === 'general' 
    ? 'My Feed' 
    : CATEGORIES.find(c => c.id === activeCategory)?.label;

  return (
    <div className="max-w-7xl mx-auto px-6 py-8">
      <div className="grid grid-cols-12 gap-6">
        {/* Sidebar */}
        <div className="col-span-3">
          <Sidebar 
            activeCategory={activeCategory}
            onCategoryChange={setActiveCategory}
          />
        </div>

        {/* Main Content */}
        <div className="col-span-9">
          <div className="flex items-center justify-between mb-6">
            <div>
              <h1 className="font-serif text-4xl font-bold mb-2">
                {categoryLabel}
              </h1>
              <p className="text-gray-600">
                Curated insights from trusted sources.
              </p>
            </div>
            <button 
              onClick={fetchNews}
              disabled={loading}
              className="flex items-center gap-2 text-gray-600 hover:text-gray-900 disabled:opacity-50"
            >
              <RefreshCw size={18} className={loading ? 'animate-spin' : ''} />
              Refresh
            </button>
          </div>

          {loading ? (
            <div className="text-center py-12">
              <div className="inline-block animate-spin rounded-full h-12 w-12 border-b-2 border-primary"></div>
              <p className="mt-4 text-gray-600">Loading news...</p>
            </div>
          ) : news.length === 0 ? (
            <div className="text-center py-12">
              <p className="text-gray-600">No news available at the moment.</p>
            </div>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {news.map((article) => (
                <NewsCard key={article.id} article={article} />
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default HomePage;