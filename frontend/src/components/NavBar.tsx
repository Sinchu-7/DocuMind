import React, { useState } from 'react';
import { Link } from 'react-router-dom';
import { Menu, X } from 'lucide-react';
import Button from './Button';

const NavBar: React.FC = () => {
  const [isOpen, setIsOpen] = useState(false);

  return (
    <nav className="bg-navy bg-opacity-80 backdrop-filter backdrop-blur-lg fixed w-full z-10">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex items-center justify-between h-16">
        <div className="flex items-center">
          <Link to="/" className="text-2xl font-bold text-lavender">DocuMind</Link>
        </div>
        <div className="hidden md:flex space-x-4 items-center">
          <Link to="/" className="text-softWhite hover:text-lavender">Home</Link>
          <Link to="/features" className="text-softWhite hover:text-lavender">Features</Link>
          <Link to="/about" className="text-softWhite hover:text-lavender">About</Link>
          <Link to="/login" className="text-softWhite hover:text-lavender">Login</Link>
          <Button as="a" href="/signup" className="ml-4">Get Started</Button>
        </div>
        <div className="md:hidden flex items-center">
          <Button onClick={() => setIsOpen(!isOpen)} className="p-2 text-softWhite">
            {isOpen ? <X size={24} /> : <Menu size={24} />}
          </Button>
        </div>
      </div>
      {isOpen && (
        <div className="md:hidden bg-navy bg-opacity-90 backdrop-filter backdrop-blur-lg px-2 pt-2 pb-3 space-y-1">
          <Link to="/" className="block text-softWhite hover:bg-deepPurple px-3 py-2 rounded-md" onClick={() => setIsOpen(false)}>Home</Link>
          <Link to="/features" className="block text-softWhite hover:bg-deepPurple px-3 py-2 rounded-md" onClick={() => setIsOpen(false)}>Features</Link>
          <Link to="/about" className="block text-softWhite hover:bg-deepPurple px-3 py-2 rounded-md" onClick={() => setIsOpen(false)}>About</Link>
          <Link to="/login" className="block text-softWhite hover:bg-deepPurple px-3 py-2 rounded-md" onClick={() => setIsOpen(false)}>Login</Link>
          <Button as="a" href="/signup" className="w-full mt-2" onClick={() => setIsOpen(false)}>Get Started</Button>
        </div>
      )}
    </nav>
  );
};

export default NavBar;
