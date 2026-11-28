import React from 'react';
import { motion } from 'framer-motion';

type CardProps = {
  title: string;
  description: string;
  icon?: React.ReactNode;
};

const Card: React.FC<CardProps> = ({ title, description, icon }) => {
  return (
    <motion.div
      className="bg-white bg-opacity-10 backdrop-filter backdrop-blur-md rounded-xl p-6 shadow-lg hover:shadow-xl transition-shadow"
      whileHover={{ scale: 1.02 }}
    >
      {icon && <div className="mb-4 text-lavender">{icon}</div>}
      <h3 className="text-2xl font-semibold text-softWhite mb-2">{title}</h3>
      <p className="text-softWhite">{description}</p>
    </motion.div>
  );
};

export default Card;
