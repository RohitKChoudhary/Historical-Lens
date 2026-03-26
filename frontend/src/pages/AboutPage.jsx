import React from 'react';
import { Sparkles, Database, Brain, TrendingUp } from 'lucide-react';

function AboutPage() {
  return (
    <div className="max-w-4xl mx-auto px-6 py-12">
      <div className="bg-white rounded-lg shadow-sm p-10">
        <h1 className="font-serif text-4xl font-bold mb-4">
          About The Historical Lens
        </h1>
        <p className="text-xl text-gray-600 mb-8">
          Connecting Past & Present through AI-Powered News Analysis
        </p>

        <div className="prose prose-lg max-w-none">
          <p className="text-gray-700 mb-6">
            The Historical Lens is an innovative news platform that bridges the gap between current events and historical context. We believe that understanding history is crucial to comprehending today's world.
          </p>

          <h2 className="font-serif text-2xl font-bold mb-4 mt-8">Our Mission</h2>
          <p className="text-gray-700 mb-6">
            To provide readers with a deeper understanding of current events by connecting them with relevant historical parallels, helping people make more informed decisions about the world around them.
          </p>

          <h2 className="font-serif text-2xl font-bold mb-4 mt-8">How It Works</h2>
          
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6 my-8">
            <div className="bg-gray-50 p-6 rounded-lg">
              <Database className="text-primary mb-3" size={32} />
              <h3 className="font-semibold text-lg mb-2">Historical Database</h3>
              <p className="text-gray-600">
                Our system indexes over 347,000 historical news articles spanning 25 years of Indian journalism.
              </p>
            </div>

            <div className="bg-gray-50 p-6 rounded-lg">
              <Brain className="text-primary mb-3" size={32} />
              <h3 className="font-semibold text-lg mb-2">AI-Powered Matching</h3>
              <p className="text-gray-600">
                Advanced keyword analysis connects today's headlines with relevant historical events.
              </p>
            </div>

            <div className="bg-gray-50 p-6 rounded-lg">
              <Sparkles className="text-primary mb-3" size={32} />
              <h3 className="font-semibold text-lg mb-2">Contextual Insights</h3>
              <p className="text-gray-600">
                Our AI chatbot provides detailed explanations of historical connections and context.
              </p>
            </div>

            <div className="bg-gray-50 p-6 rounded-lg">
              <TrendingUp className="text-primary mb-3" size={32} />
              <h3 className="font-semibold text-lg mb-2">Real-Time Updates</h3>
              <p className="text-gray-600">
                Fresh news from trusted sources, updated continuously throughout the day.
              </p>
            </div>
          </div>

          <h2 className="font-serif text-2xl font-bold mb-4 mt-8">Technology Stack</h2>
          <ul className="list-disc list-inside text-gray-700 space-y-2 mb-6">
            <li><strong>Backend:</strong> FastAPI + PostgreSQL with 347k+ historical records</li>
            <li><strong>Frontend:</strong> React with modern, responsive design</li>
            <li><strong>AI:</strong> Google Gemini for contextual explanations</li>
            <li><strong>Data Sources:</strong> NewsAPI for current events, Newsum dataset for history</li>
          </ul>

          <h2 className="font-serif text-2xl font-bold mb-4 mt-8">Why Historical Context Matters</h2>
          <p className="text-gray-700 mb-6">
            In an era of rapid information flow, understanding the historical roots of current events helps us:
          </p>
          <ul className="list-disc list-inside text-gray-700 space-y-2 mb-6">
            <li>Identify patterns and trends in politics, economics, and society</li>
            <li>Make more informed decisions about complex issues</li>
            <li>Avoid repeating past mistakes</li>
            <li>Appreciate the continuity and change in human affairs</li>
          </ul>

          <div className="bg-primary/5 border-l-4 border-primary p-6 mt-8">
            <p className="text-gray-700 italic">
              "Those who cannot remember the past are condemned to repeat it."
            </p>
            <p className="text-gray-600 text-sm mt-2">— George Santayana</p>
          </div>
        </div>
      </div>
    </div>
  );
}

export default AboutPage;