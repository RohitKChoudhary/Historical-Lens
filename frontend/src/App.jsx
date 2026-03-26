import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Layout from './components/Layout/Layout';
import HomePage from './pages/HomePage';
import CategoryPage from './pages/CategoryPage';
import ArticleDetailPage from './pages/ArticleDetailPage';
import AboutPage from './pages/AboutPage';
import ChatbotButton from './components/Chatbot/ChatbotButton';

function App() {
  return (
    <Router>
      <Layout>
        <Routes>
          <Route path="/" element={<HomePage />} />
          <Route path="/category/:categoryId" element={<CategoryPage />} />
          <Route path="/article/:newsId" element={<ArticleDetailPage />} />
          <Route path="/about" element={<AboutPage />} />
        </Routes>
        <ChatbotButton />
      </Layout>
    </Router>
  );
}

export default App;