import React, { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { ArrowLeft, ExternalLink } from 'lucide-react';
import { newsAPI } from '../services/api';

function ArticleDetailPage() {
  const { newsId } = useParams();
  const navigate = useNavigate();
  const [article, setArticle] = useState(null);
  const [historicalMatches, setHistoricalMatches] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchArticleAndHistory();
  }, [newsId]);

  const fetchArticleAndHistory = async () => {
    setLoading(true);
    try {
      // Fetch article details
      const articleData = await newsAPI.getNewsById(newsId);
      setArticle(articleData);

      // Fetch historical connections
      const historyData = await newsAPI.getHistoricalConnections(newsId);
      setHistoricalMatches(historyData.historical_matches || []);
    } catch (error) {
      console.error('Error fetching data:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="inline-block animate-spin rounded-full h-12 w-12 border-b-2 border-primary"></div>
      </div>
    );
  }

  if (!article) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <p className="text-gray-600">Article not found.</p>
      </div>
    );
  }

  return (
    <div className="max-w-7xl mx-auto px-6 py-8">
      <button 
        onClick={() => navigate('/')}
        className="flex items-center gap-2 text-gray-600 hover:text-gray-900 mb-6"
      >
        <ArrowLeft size={20} />
        Back to Feed
      </button>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        {/* Article Card */}
        <div className="bg-white rounded-lg shadow-sm p-8">
          <div className="text-sm text-secondary font-medium mb-2 uppercase">
            {article.source} • {new Date(article.published_at).toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' })}
          </div>
          <h1 className="font-serif text-3xl font-bold mb-4">
            {article.title}
          </h1>
          <p className="text-gray-600 mb-6">
            {article.summary}
          </p>
          <p className="text-gray-500 italic mb-8">
            {article.content || 'Full article content...'}
          </p>
          <div className="flex gap-4">
            <a
              href={article.url}
              target="_blank"
              rel="noopener noreferrer"
              className="flex-1 bg-primary text-white py-3 rounded-lg font-medium text-center hover:bg-primary/90 transition"
            >
              Read Full Article
            </a>
            <button className="p-3 border border-gray-300 rounded-lg hover:bg-gray-50">
              <ExternalLink size={20} />
            </button>
          </div>
        </div>

        {/* Historical Timeline */}
        <div className="bg-white rounded-lg shadow-sm p-8">
          <h2 className="font-serif text-2xl font-bold mb-2">
            Historical Resonance
          </h2>
          <p className="text-gray-600 mb-6">
            Our AI has analyzed this event and found significant parallels in history. Understanding these connections helps provide context to today's breaking news.
          </p>

          <h3 className="text-gray-500 uppercase tracking-wide text-sm font-semibold mb-6">
            Timeline of Related Events
          </h3>

          {historicalMatches.length === 0 ? (
            <div className="text-center py-8 text-gray-500">
              No historical matches found for this article.
            </div>
          ) : (
            <>
              {historicalMatches.map((event, idx) => (
                <div key={idx} className="relative pl-8 pb-8 border-l-2 border-secondary last:border-l-0 last:pb-0">
                  <div className="absolute left-0 top-0 w-4 h-4 bg-secondary rounded-full -translate-x-[9px]" />
                  <div className="bg-gray-50 rounded-lg p-4">
                    <div className="text-secondary font-semibold text-sm mb-2">
                      {event.year}
                    </div>
                    <div className="flex items-start justify-between gap-4 mb-2">
                      <h4 className="font-serif text-lg font-bold">
                        {event.title}
                      </h4>
                      <span className="text-xs bg-secondary/20 text-secondary px-2 py-1 rounded whitespace-nowrap">
                        ⭐ {Math.round(event.match_score * 100)}% Match
                      </span>
                    </div>
                    <div className="text-xs text-gray-500 bg-white p-3 rounded border border-gray-200">
                      <div className="font-medium mb-1">💡 Why it's connected</div>
                      Common keywords: {event.common_keywords?.join(', ')}
                    </div>
                  </div>
                </div>
              ))}

              <div className="text-center text-gray-400 text-sm mt-6">
                End of historical analysis.
              </div>
            </>
          )}
        </div>
      </div>
    </div>
  );
}

export default ArticleDetailPage;