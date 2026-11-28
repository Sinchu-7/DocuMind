import React from 'react';
import { motion } from 'framer-motion';

interface ButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement> {
  children: React.ReactNode;
}

const Button: React.FC<ButtonProps> = ({ children, className = '', ...rest }) => {
  return (
    <motion.button
      whileHover={{ scale: 1.05 }}
      whileTap={{ scale: 0.95 }}
      className={`px-6 py-2 rounded-lg bg-lavender text-navy font-semibold shadow-lg transition-colors hover:bg-deepPurple ${className}`}
      {...rest}
    >
      {children}
    </motion.button>
  );
};

export default Button;
