import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../components/AuthContext';
import toast from 'react-hot-toast';

export default function Register() {
  const [name,     setName]     = useState('');
  const [email,    setEmail]    = useState('');
  const [password, setPassword] = useState('');
  const [loading,  setLoading]  = useState(false);
  const { register } = useAuth();
  const nav = useNavigate();

  const submit = async e => {
    e.preventDefault();
    if (password.length < 6) { toast.error('Password must be at least 6 characters'); return; }
    setLoading(true);
    try {
      await register(name, email, password);
      toast.success('Account created! Welcome to Customify 🎉');
      nav('/dashboard');
    } catch (err) {
      toast.error(err?.response?.data?.detail || 'Registration failed');
    } finally { setLoading(false); }
  };

  return (
    <div style={{
      minHeight:'100vh', display:'flex', alignItems:'center', justifyContent:'center',
      background:'radial-gradient(ellipse at 50% 0%,rgba(124,58,237,.15) 0%,transparent 70%)',
      padding:24,
    }}>
      <div className="card fade-in" style={{ width:'100%', maxWidth:420 }}>
        <div style={{ textAlign:'center', marginBottom:28 }}>
          <span style={{ fontSize:44 }}>✨</span>
          <h1 style={{ fontSize:24, fontWeight:800, marginTop:10 }}>
            Join <span className="grad">Customify</span>
          </h1>
          <p style={{ color:'var(--muted)', marginTop:6, fontSize:14 }}>Create your free account in seconds</p>
        </div>

        <form onSubmit={submit} style={{ display:'flex', flexDirection:'column', gap:16 }}>
          <div>
            <label>Full Name</label>
            <input type="text" placeholder="Your Name" value={name}
              onChange={e=>setName(e.target.value)} required />
          </div>
          <div>
            <label>Email Address</label>
            <input type="email" placeholder="you@example.com" value={email}
              onChange={e=>setEmail(e.target.value)} required autoComplete="email" />
          </div>
          <div>
            <label>Password</label>
            <input type="password" placeholder="Min. 6 characters" value={password}
              onChange={e=>setPassword(e.target.value)} required autoComplete="new-password" />
          </div>
          <button type="submit" className="btn btn-primary btn-lg"
            disabled={loading} style={{ marginTop:6, justifyContent:'center' }}>
            {loading ? <><div className="spinner"/>Creating Account…</> : '🚀 Create Free Account'}
          </button>
        </form>

        <p style={{ textAlign:'center', marginTop:22, fontSize:14, color:'var(--muted)' }}>
          Already have an account?{' '}
          <Link to="/login" style={{ color:'var(--plight)', fontWeight:600, textDecoration:'none' }}>
            Sign in →
          </Link>
        </p>
      </div>
    </div>
  );
}
