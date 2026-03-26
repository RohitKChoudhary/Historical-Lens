import React from 'react';

const Loading = () => (
  <div className="flex flex-col items-center justify-center py-20">
    <div className="w-12 h-12 border-4 border-primary/20 border-t-primary rounded-full animate-spin"></div>
    <p className="mt-4 text-gray-500 font-serif italic">Consulting the archives...</p>
  </div>
);

export default Loading;