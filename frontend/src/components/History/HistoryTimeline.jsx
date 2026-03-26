import React from 'react';
import { ArrowLeft } from 'lucide-react';

const HistoricalTimeline = ({ article, historyData, onBack }) => (
  <div className="animate-in fade-in slide-in-from-bottom-4 duration-500">
    <button onClick={onBack} className="flex items-center gap-2 text-gray-500 hover:text-primary mb-6 transition">
      <ArrowLeft size={20} /> Back to Feed
    </button>
    <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
      <div className="bg-white p-8 rounded-xl shadow-sm border-t-4 border-primary">
        <h2 className="font-serif text-3xl font-bold mb-4">{article.title}</h2>
        <p className="text-gray-700 leading-relaxed italic border-l-4 border-cream pl-4">{article.summary}</p>
      </div>
      <div className="space-y-6">
        <h3 className="font-serif text-2xl font-bold text-primary">Historical Resonance</h3>
        {historyData.map((event, i) => (
          <div key={i} className="relative pl-8 border-l-2 border-secondary pb-6">
            <div className="absolute -left-[9px] top-0 w-4 h-4 bg-secondary rounded-full" />
            <div className="bg-white p-4 rounded-lg shadow-sm border border-gray-100">
              <span className="text-secondary font-bold text-sm">{event.year}</span>
              <h4 className="font-bold text-lg mb-1">{event.title}</h4>
              <p className="text-sm text-gray-600 mb-2">{event.description}</p>
              <div className="text-xs bg-cream p-2 rounded text-primary font-medium">
                💡 {event.reason}
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  </div>
);

export default HistoricalTimeline;