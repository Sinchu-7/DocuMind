import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import NavBar from './components/NavBar';
import LandingPage from './pages/LandingPage';
import ChatPage from './pages/ChatPage';
import Features from './pages/Features';
import About from './pages/About';
import Login from './pages/Login';
import Signup from './pages/Signup';

const App: React.FC = () => {
  return (
    <Router>
      <NavBar />
      <Routes>
        <Route path="/" element={<LandingPage />} />
        <Route path="/features" element={<Features />} />
        <Route path="/about" element={<About />} />
        <Route path="/login" element={<Login />} />
        <Route path="/signup" element={<Signup />} />
          <Route path="/chat" element={<ChatPage />} />
            <Route path="/upload" element={<UploadPage />} />
          {/* Additional routes can be added here */}
      </Routes>
    </Router>
  );
};

export default App;
