import React from 'react';
import Card from '../components/Card';
import { motion } from 'framer-motion';
import { Upload, Database, Search } from 'lucide-react';

const Features: React.FC = () => {
  const cards = [
    {
      title: 'Upload Documents',
      description: 'Drag‑and‑drop PDFs, see progress, and manage your library.',
      icon: <Upload size={48} />,
    },
    {
      title: 'Semantic Search',
      description: 'Instantly find relevant passages across all your files.',
      icon: <Search size={48} />,
    },
    {
      title: 'AI‑Powered Answers',
      description: 'Ask natural‑language questions and get answers with page‑level citations.',
      icon: <Database size={48} />,
    },
  ];

  return (
    <section className="min-h-screen py-20 bg-gradient-to-br from-deepPurple to-navy text-softWhite px-4">
      <motion.h2
        className="text-4xl md:text-5xl font-bold text-center mb-12"
        initial={{ opacity: 0, y: -20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.6 }}
      >
        Features
      </motion.h2>
      <div className="grid md:grid-cols-3 gap-8 max-w-6xl mx-auto">
        {cards.map((c) => (
          <Card key={c.title} title={c.title} description={c.description} icon={c.icon} />
        ))}
      </div>
    </section>
  );
};

export default Features;
