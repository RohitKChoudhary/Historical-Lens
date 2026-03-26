import React from 'react';
import { useNavigate } from 'react-router-dom';
import { Sparkles, ExternalLink } from 'lucide-react';
import { PLACEHOLDER_IMAGES } from '../../utils/constants';

function NewsCard({ article }) {
  const navigate = useNavigate();

  const handleConnectHistory = () => {
    navigate(`/article/${article.id}`);
  };

  const handleReadArticle = () => {
    if (article.url) {
      window.open(article.url, '_blank');
    }
  };

  const imageUrl = article.image || PLACEHOLDER_IMAGES[article.category] || PLACEHOLDER_IMAGES.general;

  return (
    <div className="bg-white rounded-lg shadow-sm overflow-hidden hover:shadow-md transition">
      <div className="h-48 bg-gray-200 relative">
        <img 
          src={imageUrl} 
          alt={article.title}
          className="w-full h-full object-cover"
          onError={(e) => {
            e.target.src = PLACEHOLDER_IMAGES[article.category] || PLACEHOLDER_IMAGES.general;
          }}
        />
        <div className="absolute top-3 left-3 text-xs font-medium bg-white px-3 py-1 rounded-full capitalize">
          {article.category}
        </div>
      </div>
      
      <div className="p-5">
        <div className="text-xs text-secondary font-semibold mb-2 uppercase">
          {article.source} • {new Date(article.published_at).toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' })}
        </div>
        
        <h3 className="font-serif text-lg font-bold mb-2 line-clamp-2">
          {article.title}
        </h3>
        
        <p className="text-gray-600 text-sm mb-4 line-clamp-2">
          {article.summary}
        </p>
        
        <div className="flex gap-2">
          <button 
            onClick={handleConnectHistory}
            className="flex-1 bg-primary text-white py-2.5 rounded-lg text-sm font-medium hover:bg-primary/90 transition flex items-center justify-center gap-2"
          >
            <Sparkles size={16} />
            Connect History
          </button>
          <button 
            onClick={handleReadArticle}
            className="p-2.5 border border-gray-300 rounded-lg hover:bg-gray-50"
          >
            <ExternalLink size={16} />
          </button>
        </div>
      </div>
    </div>
  );
}

export default NewsCard;