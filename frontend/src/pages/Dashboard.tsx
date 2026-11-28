import React from 'react';
import { motion } from 'framer-motion';

const Dashboard: React.FC = () => {
  return (
    <section className="min-h-screen bg-gradient-to-br from-navy to-deepPurple text-softWhite p-4">
      <motion.h2
        className="text-3xl font-bold mb-4"
        initial={{ opacity: 0, y: -20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5 }}
      >
        Dashboard (Coming Soon)
      </motion.h2>
      {/* Placeholder for future dashboard components */}
    </section>
  );
};

export default Dashboard;
