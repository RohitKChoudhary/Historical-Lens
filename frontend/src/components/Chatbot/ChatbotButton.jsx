import React, { useState } from 'react';
import { Sparkles } from 'lucide-react';
import ChatbotModal from './ChatbotModal';

function ChatbotButton() {
  const [showChatbot, setShowChatbot] = useState(false);

  return (
    <>
      <button
        onClick={() => setShowChatbot(!showChatbot)}
        className="fixed bottom-6 right-6 w-14 h-14 bg-primary text-white rounded-full shadow-lg hover:bg-primary/90 transition flex items-center justify-center z-50"
      >
        <Sparkles size={24} />
      </button>

      {showChatbot && (
        <ChatbotModal onClose={() => setShowChatbot(false)} />
      )}
    </>
  );
}

export default ChatbotButton;