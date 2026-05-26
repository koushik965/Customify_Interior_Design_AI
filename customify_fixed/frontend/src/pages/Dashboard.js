import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import axios from 'axios';
import { useAuth } from '../components/AuthContext';

// Fix: use env variable instead of hardcoded localhost
const API = process.env.REACT_APP_API_URL || '';

export default function Dashboard() {
  const { user } = useAuth();
  const [designs, setDesigns] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    axios.get('/api/design/history')
      .then(r => setDesigns(r.data))
      .catch(console.error)
      .finally(() => setLoading(false));
  }, []);

  const stats = [
    { label:'Total Designs', value:designs.length, color:'var(--primary)' },
    { label:'Completed',     value:designs.filter(d=>d.status==='completed').length, color:'var(--green)' },
    { label:'Styles Used',   value:new Set(designs.map(d=>d.style)).size, color:'var(--accent)' },
  ];

  return (
    <div style={{ maxWidth:1100, margin:'0 auto', padding:'40px 24px' }} className="fade-in">
      <div style={{ marginBottom:36 }}>
        <h1 style={{ fontSize:30, fontWeight:800 }}>
          Welcome back, <span className="grad">{user?.name?.split(' ')[0]}</span> 👋
        </h1>
        <p style={{ color:'var(--muted)', marginTop:6 }}>Ready to transform another room?</p>
      </div>

      {/* Stats */}
      <div style={{ display:'grid', gridTemplateColumns:'repeat(auto-fit,minmax(180px,1fr))', gap:18, marginBottom:36 }}>
        {stats.map(s => (
          <div key={s.label} className="card" style={{ textAlign:'center' }}>
            <div style={{ fontSize:34, fontWeight:900, color:s.color }}>{s.value}</div>
            <div style={{ fontSize:13, color:'var(--muted)', marginTop:4 }}>{s.label}</div>
          </div>
        ))}
      </div>

      {/* CTA card */}
      <div style={{
        background:'linear-gradient(135deg,rgba(124,58,237,.2),rgba(245,158,11,.12))',
        border:'1px solid rgba(124,58,237,.3)', borderRadius:20,
        padding:'40px 32px', marginBottom:40, textAlign:'center',
      }}>
        <div style={{ fontSize:52, marginBottom:14 }}>🏠✨</div>
        <h2 style={{ fontSize:22, fontWeight:700, marginBottom:8 }}>Start a New Design</h2>
        <p style={{ color:'var(--muted)', marginBottom:24, maxWidth:480, margin:'0 auto 24px' }}>
          Upload a room photo and get your AI redesign, cost estimate, product links & 2D blueprint
        </p>
        <Link to="/studio" className="btn btn-primary btn-lg">🎨 Open Design Studio</Link>
      </div>

      {/* Recent designs */}
      {loading ? (
        <div style={{ textAlign:'center', padding:40 }}>
          <div className="spinner" style={{ margin:'0 auto', width:32, height:32, borderWidth:3 }} />
        </div>
      ) : designs.length > 0 ? (
        <>
          <div style={{ display:'flex', justifyContent:'space-between', alignItems:'center', marginBottom:18 }}>
            <h2 style={{ fontSize:18, fontWeight:700 }}>Recent Designs</h2>
            <Link to="/history" style={{ color:'var(--plight)', fontSize:13, textDecoration:'none' }}>View All →</Link>
          </div>
          <div style={{ display:'grid', gridTemplateColumns:'repeat(auto-fill,minmax(270px,1fr))', gap:18 }}>
            {designs.slice(0,3).map(d => <DesignCard key={d.id} design={d} />)}
          </div>
        </>
      ) : null}
    </div>
  );
}

function DesignCard({ design: d }) {
  const src = (d.generated_image || d.original_image)
    ? `${API}${d.generated_image || d.original_image}` : null;
  return (
    <div className="card" style={{ padding:0, overflow:'hidden' }}>
      <div style={{ height:150, background:'var(--card2)', position:'relative' }}>
        {src && <img src={src} alt="design" style={{ width:'100%', height:'100%', objectFit:'cover' }}
          onError={e=>e.target.style.display='none'} />}
        <span className="badge badge-purple" style={{ position:'absolute', top:8, right:8 }}>{d.style}</span>
      </div>
      <div style={{ padding:'12px 14px' }}>
        <div style={{ fontSize:14, fontWeight:600, textTransform:'capitalize' }}>
          {(d.room_type||'room').replace('_',' ')} Design
        </div>
        <div style={{ fontSize:11, color:'var(--muted)', marginTop:2 }}>
          {d.created_at ? new Date(d.created_at).toLocaleDateString() : ''}
        </div>
        <span className={`badge ${d.status==='completed'?'badge-green':'badge-amber'}`} style={{ marginTop:8 }}>
          {d.status}
        </span>
      </div>
    </div>
  );
}
