import React from 'react';
import { useNavigate } from 'react-router-dom';
import Button from '../components/Button';

const Signup: React.FC = () => {
  const navigate = useNavigate();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    // Placeholder: call backend /auth/register
    navigate('/login');
  };

  return (
    <section className="min-h-screen flex items-center justify-center bg-gradient-to-br from-navy to-deepPurple text-softWhite">
      <form className="bg-white bg-opacity-10 backdrop-filter backdrop-blur-md p-8 rounded-xl shadow-lg w-full max-w-md" onSubmit={handleSubmit}>
        <h2 className="text-2xl font-bold mb-6 text-center">Sign Up</h2>
        <div className="mb-4">
          <label className="block mb-1">Name</label>
          <input type="text" className="w-full px-3 py-2 rounded bg-white bg-opacity-20 text-softWhite focus:outline-none" required />
        </div>
        <div className="mb-4">
          <label className="block mb-1">Email</label>
          <input type="email" className="w-full px-3 py-2 rounded bg-white bg-opacity-20 text-softWhite focus:outline-none" required />
        </div>
        <div className="mb-4">
          <label className="block mb-1">Password</label>
          <input type="password" className="w-full px-3 py-2 rounded bg-white bg-opacity-20 text-softWhite focus:outline-none" required />
        </div>
        <Button type="submit" className="w-full mt-4">Create Account</Button>
      </form>
    </section>
  );
};

export default Signup;
