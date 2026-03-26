import React from 'react';
import { Newspaper, Briefcase, Cpu, Trophy, FlaskConical, Heart, Film } from 'lucide-react';
import { CATEGORIES } from '../../utils/constants';

const ICONS = {
  general: Newspaper,
  business: Briefcase,
  technology: Cpu,
  sports: Trophy,
  science: FlaskConical,
  health: Heart,
  entertainment: Film,
};

function Sidebar({ activeCategory, onCategoryChange }) {
  return (
    <div className="space-y-6">
      <div className="bg-white rounded-lg shadow-sm p-6">
        <h2 className="font-serif text-xl font-bold mb-4">Sections</h2>
        <div className="space-y-1">
          {CATEGORIES.map((cat) => {
            const Icon = ICONS[cat.id];
            const isActive = activeCategory === cat.id;
            return (
              <button
                key={cat.id}
                onClick={() => onCategoryChange(cat.id)}
                className={`w-full flex items-center gap-3 px-4 py-3 rounded-lg transition ${
                  isActive 
                    ? 'bg-primary text-white' 
                    : 'text-gray-700 hover:bg-gray-100'
                }`}
              >
                <Icon size={18} />
                <span className="font-medium">{cat.label}</span>
              </button>
            );
          })}
        </div>
      </div>

      <div className="bg-gray-50 rounded-lg p-6">
        <h3 className="font-serif text-lg font-bold mb-2">Historical Context</h3>
        <p className="text-gray-600 text-sm">
          Discover how today's headlines echo the events of the past. Our AI connects the dots for you.
        </p>
      </div>
    </div>
  );
}

export default Sidebar;