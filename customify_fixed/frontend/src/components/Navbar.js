import React, { useState } from 'react';
import { Link, useLocation, useNavigate } from 'react-router-dom';
import { useAuth } from './AuthContext';

export default function Navbar() {
  const { user, logout } = useAuth();
  const loc = useLocation();
  const nav = useNavigate();
  // NOTE: open state removed; it was unused and breaks CI builds with unused-vars.
  // const [open, setOpen] = useState(false);


  const active = p => loc.pathname === p;

  const handleLogout = () => { logout(); nav('/'); setOpen(false); };

  return (
    <nav style={{
      background: 'rgba(13,13,26,.96)', backdropFilter: 'blur(14px)',
      borderBottom: '1px solid var(--border)', padding: '0 28px',
      display: 'flex', alignItems: 'center', justifyContent: 'space-between',
      height: 62, position: 'sticky', top: 0, zIndex: 200,
    }}>
      {/* Logo */}
      <Link to="/" style={{ textDecoration: 'none', display: 'flex', alignItems: 'center', gap: 9 }}>
        <span style={{ fontSize: 26 }}>🏠</span>
        <span style={{
          fontWeight: 900, fontSize: 20, letterSpacing: '-.3px',
          background: 'linear-gradient(135deg,#a855f7,#f59e0b)',
          WebkitBackgroundClip: 'text', WebkitTextFillColor: 'transparent',
        }}>Customify</span>
      </Link>

      {/* Desktop links */}
      <div style={{ display: 'flex', alignItems: 'center', gap: 6 }}>
        {user ? (
          <>
            <NavLink to="/dashboard" label="Dashboard"      active={active('/dashboard')} />
            <NavLink to="/studio"    label="🎨 Design Studio" active={active('/studio')} />
            <NavLink to="/history"   label="History"        active={active('/history')} />
            <div style={{ width: 1, height: 22, background: 'var(--border)', margin: '0 6px' }} />
            <span style={{ fontSize: 13, color: 'var(--muted)', marginRight: 4 }}>
              Hi, {user.name.split(' ')[0]}
            </span>
            <button className="btn btn-outline btn-sm" onClick={handleLogout}>Logout</button>
          </>
        ) : (
          <>
            <NavLink to="/login"    label="Login"       active={active('/login')} />
            <Link to="/register" className="btn btn-primary btn-sm">Get Started Free</Link>
          </>
        )}
      </div>
    </nav>
  );
}

function NavLink({ to, label, active }) {
  return (
    <Link to={to} style={{
      color: active ? 'var(--plight)' : 'var(--muted)',
      textDecoration: 'none', fontSize: 14, fontWeight: active ? 600 : 400,
      padding: '5px 11px', borderRadius: 8,
      background: active ? 'rgba(168,85,247,.12)' : 'transparent',
      transition: 'all .18s',
    }}>{label}</Link>
  );
}
