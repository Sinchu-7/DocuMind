import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import Button from '../components/Button';

const Login: React.FC = () => {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const navigate = useNavigate();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    // Placeholder: call backend /auth/login
    // For now just navigate to dashboard placeholder
    navigate('/');
  };

  return (
    <section className="min-h-screen flex items-center justify-center bg-gradient-to-br from-navy to-deepPurple text-softWhite">
      <form className="bg-white bg-opacity-10 backdrop-filter backdrop-blur-md p-8 rounded-xl shadow-lg w-full max-w-md" onSubmit={handleSubmit}>
        <h2 className="text-2xl font-bold mb-6 text-center">Login</h2>
        <div className="mb-4">
          <label className="block mb-1">Email</label>
          <input type="email" value={email} onChange={e => setEmail(e.target.value)} className="w-full px-3 py-2 rounded bg-white bg-opacity-20 text-softWhite focus:outline-none" required />
        </div>
        <div className="mb-4">
          <label className="block mb-1">Password</label>
          <input type="password" value={password} onChange={e => setPassword(e.target.value)} className="w-full px-3 py-2 rounded bg-white bg-opacity-20 text-softWhite focus:outline-none" required />
        </div>
        <Button type="submit" className="w-full mt-4">Login</Button>
      </form>
    </section>
  );
};

export default Login;
