import React from 'react';
import { motion } from 'framer-motion';

const About: React.FC = () => {
  return (
    <section className="min-h-screen py-20 bg-gradient-to-br from-navy to-deepPurple text-softWhite px-4">
      <motion.div
        className="max-w-4xl mx-auto"
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.6 }}
      >
        <h2 className="text-4xl md:text-5xl font-bold mb-6">About DocuMind</h2>
        <p className="text-lg mb-4">
          DocuMind is an AI‑powered document intelligence platform that lets you upload PDFs, extract their content, and ask natural‑language questions. Answers are generated using Retrieval‑Augmented Generation (RAG) and always include page‑level citations.
        </p>
        <p className="text-lg">
          Built with a modern full‑stack architecture: React + Vite on the frontend, FastAPI on the backend, MongoDB for metadata, ChromaDB for vector embeddings, and configurable LLM providers for generation.
        </p>
      </motion.div>
    </section>
  );
};

export default About;
