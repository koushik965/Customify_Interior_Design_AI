import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../components/AuthContext';
import toast from 'react-hot-toast';

export default function Login() {
  const [email,    setEmail]    = useState('');
  const [password, setPassword] = useState('');
  const [loading,  setLoading]  = useState(false);
  const { login } = useAuth();
  const nav = useNavigate();

  const submit = async e => {
    e.preventDefault();
    setLoading(true);
    try {
      await login(email, password);
      toast.success('Welcome back!');
      nav('/dashboard');
    } catch (err) {
      toast.error(err?.response?.data?.detail || 'Login failed');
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
          <span style={{ fontSize:44 }}>🏠</span>
          <h1 style={{ fontSize:24, fontWeight:800, marginTop:10 }}>
            Welcome back to <span className="grad">Customify</span>
          </h1>
          <p style={{ color:'var(--muted)', marginTop:6, fontSize:14 }}>Sign in to your account</p>
        </div>

        <form onSubmit={submit} style={{ display:'flex', flexDirection:'column', gap:16 }}>
          <div>
            <label>Email Address</label>
            <input type="email" placeholder="you@example.com" value={email}
              onChange={e=>setEmail(e.target.value)} required autoComplete="email" />
          </div>
          <div>
            <label>Password</label>
            <input type="password" placeholder="••••••••" value={password}
              onChange={e=>setPassword(e.target.value)} required autoComplete="current-password" />
          </div>
          <button type="submit" className="btn btn-primary btn-lg"
            disabled={loading} style={{ marginTop:6, justifyContent:'center' }}>
            {loading ? <><div className="spinner"/>Signing in…</> : 'Sign In'}
          </button>
        </form>

        <p style={{ textAlign:'center', marginTop:22, fontSize:14, color:'var(--muted)' }}>
          No account?{' '}
          <Link to="/register" style={{ color:'var(--plight)', fontWeight:600, textDecoration:'none' }}>
            Create one free →
          </Link>
        </p>
      </div>
    </div>
  );
}
