import React from 'react';
import { motion } from 'framer-motion';
import Button from './components/Button';

const LandingPage: React.FC = () => {
  return (
    <section className="min-h-screen flex flex-col justify-center items-center bg-gradient-to-br from-navy to-deepPurple text-softWhite px-4 text-center">
      <motion.h1
        className="text-5xl md:text-6xl font-bold mb-6"
        initial={{ opacity: 0, y: -20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.8 }}
      >
        DocuMind – AI‑Powered Document Intelligence
      </motion.h1>
      <motion.p
        className="text-xl md:text-2xl max-w-2xl mb-8"
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ delay: 0.5, duration: 0.8 }}
      >
        Upload, search, and ask questions across all your PDFs with precise page‑level citations.
      </motion.p>
      <motion.div
        initial={{ scale: 0.9 }}
        animate={{ scale: 1 }}
        transition={{ delay: 1, duration: 0.6 }}
      >
        <Button href="/signup" className="text-navy bg-lavender hover:bg-deepPurple">Get Started</Button>
      </motion.div>
    </section>
  );
};

export default LandingPage;
