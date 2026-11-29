import React from 'react';
import ChatBox from '../components/ChatBox';

const ChatPage: React.FC = () => {
  return (
    <div className="h-screen flex flex-col">
      <h1 className="text-2xl font-bold text-center my-4">DocuMind Chat</h1>
      <ChatBox />
    </div>
  );
};

export default ChatPage;
