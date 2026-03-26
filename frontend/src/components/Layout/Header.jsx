import React from 'react';
import { Link } from 'react-router-dom';
import { Newspaper } from 'lucide-react';

function Header() {
  return (
    <header className="bg-white border-b border-gray-200">
      <div className="max-w-7xl mx-auto px-6 py-4 flex items-center justify-between">
        <Link to="/" className="flex items-center gap-3">
          <div className="w-10 h-10 bg-primary rounded-lg flex items-center justify-center">
            <Newspaper className="text-white" size={24} />
          </div>
          <div>
            <h1 className="font-serif text-xl font-bold">The Historical Lens</h1>
            <p className="text-xs text-gray-500">CONNECTING PAST & PRESENT</p>
          </div>
        </Link>
        <nav className="flex gap-8">
          <Link to="/" className="text-gray-700 hover:text-gray-900">
            Latest News
          </Link>
          <Link to="/about" className="text-gray-700 hover:text-gray-900">
            About Project
          </Link>
        </nav>
      </div>
    </header>
  );
}

export default Header;