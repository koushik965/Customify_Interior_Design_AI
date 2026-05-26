import React from 'react';
import { Link } from 'react-router-dom';

const STEPS = [
  { n:'01', title:'Upload Photo',      desc:'Drag & drop any room photo — JPEG, PNG, or WebP.' },
  { n:'02', title:'Pick Your Style',   desc:'Choose from 7 AI design styles including Luxury, Boho & Scandi.' },
  { n:'03', title:'AI Generates',      desc:'Stable Diffusion redesigns your room in seconds.' },
  { n:'04', title:'Download & Shop',   desc:'Get cost estimate, product links & 2D blueprint PDF.' },
];

const FEATURES = [
  { icon:'📸', title:'Smart Room Analysis',    desc:'AI detects room type, furniture & estimates dimensions from a single photo.' },
  { icon:'🤖', title:'Stable Diffusion AI',    desc:'Industry-leading img2img generation with ControlNet keeps your room layout intact.' },
  { icon:'💰', title:'INR Cost Breakdown',     desc:'Budget, Mid-Range & Premium tiers with itemised furniture prices.' },
  { icon:'🛒', title:'Shop the Look',          desc:'Clickable Amazon & Flipkart links for every item in your new design.' },
  { icon:'📐', title:'2D Blueprint PDF',       desc:'Professional floor plan with dimensions, furniture layout & annotations.' },
  { icon:'🗂️', title:'Design History',        desc:'Save, compare & re-generate all your past designs any time.' },
];

const STYLES = [
  { id:'modern',       label:'Modern',       color:'#7c3aed' },
  { id:'minimalist',   label:'Minimalist',   color:'#6b7280' },
  { id:'bohemian',     label:'Bohemian',     color:'#d97706' },
  { id:'scandinavian', label:'Scandinavian', color:'#059669' },
  { id:'luxury',       label:'Luxury',       color:'#b45309' },
  { id:'industrial',   label:'Industrial',   color:'#4b5563' },
  { id:'rustic',       label:'Rustic',       color:'#92400e' },
];

export default function Landing() {
  return (
    <div style={{ overflowX: 'hidden' }}>

      {/* ── HERO ─────────────────────────────────────────────────────────── */}
      <section style={{
        minHeight: '91vh', display: 'flex', flexDirection: 'column',
        alignItems: 'center', justifyContent: 'center',
        textAlign: 'center', padding: '70px 24px 60px',
        background: 'radial-gradient(ellipse 80% 60% at 50% -10%, rgba(124,58,237,.22) 0%, transparent 70%)',
      }}>
        <span className="badge badge-purple" style={{ marginBottom: 18, fontSize: 12 }}>
          ✨ AI-Powered Interior Design Platform
        </span>
        <h1 style={{ fontSize: 'clamp(34px,6vw,72px)', fontWeight: 900, lineHeight: 1.08, maxWidth: 820 }}>
          Transform Any Room with <span className="grad">AI Interior Design</span>
        </h1>
        <p style={{ fontSize: 18, color: 'var(--muted)', maxWidth: 540, marginTop: 22, lineHeight: 1.75 }}>
          Upload a photo of your room. Our AI redesigns it, estimates the full cost,
          links every product, and generates a 2D blueprint — all in one click.
        </p>
        <div style={{ display:'flex', gap:14, marginTop:38, flexWrap:'wrap', justifyContent:'center' }}>
          <Link to="/register" className="btn btn-primary btn-lg">✨ Start Designing Free</Link>
          <Link to="/login"    className="btn btn-outline btn-lg">Sign In</Link>
        </div>
        {/* Stats */}
        <div style={{ display:'flex', gap:44, marginTop:54, flexWrap:'wrap', justifyContent:'center' }}>
          {[['7','Design Styles'],['< 30s','AI Generation'],['3 Tiers','Cost Estimates'],['100%','Free to Try']].map(([v,l])=>(
            <div key={l} style={{ textAlign:'center' }}>
              <div style={{ fontSize:28, fontWeight:800, color:'var(--plight)' }}>{v}</div>
              <div style={{ fontSize:12, color:'var(--muted)', marginTop:2 }}>{l}</div>
            </div>
          ))}
        </div>
      </section>

      {/* ── HOW IT WORKS ─────────────────────────────────────────────────── */}
      <section style={{ padding:'80px 24px', maxWidth:1100, margin:'0 auto' }}>
        <h2 style={{ textAlign:'center', fontSize:36, fontWeight:800, marginBottom:10 }}>How It Works</h2>
        <p style={{ textAlign:'center', color:'var(--muted)', marginBottom:52 }}>Four simple steps to your dream room</p>
        <div style={{ display:'grid', gridTemplateColumns:'repeat(auto-fit,minmax(220px,1fr))', gap:22 }}>
          {STEPS.map(s => (
            <div key={s.n} className="card" style={{ textAlign:'center', padding:'30px 20px' }}>
              <div style={{
                width:52, height:52, borderRadius:'50%', margin:'0 auto 16px',
                background:'linear-gradient(135deg,#7c3aed,#a855f7)',
                display:'flex', alignItems:'center', justifyContent:'center',
                fontSize:18, fontWeight:800, color:'#fff',
              }}>{s.n}</div>
              <h3 style={{ fontSize:16, fontWeight:700, marginBottom:8 }}>{s.title}</h3>
              <p style={{ fontSize:13, color:'var(--muted)', lineHeight:1.65 }}>{s.desc}</p>
            </div>
          ))}
        </div>
      </section>

      {/* ── FEATURES ─────────────────────────────────────────────────────── */}
      <section style={{ padding:'80px 24px', background:'var(--card)' }}>
        <div style={{ maxWidth:1100, margin:'0 auto' }}>
          <h2 style={{ textAlign:'center', fontSize:36, fontWeight:800, marginBottom:10 }}>Everything You Need</h2>
          <p style={{ textAlign:'center', color:'var(--muted)', marginBottom:52 }}>One platform, complete design workflow</p>
          <div style={{ display:'grid', gridTemplateColumns:'repeat(auto-fit,minmax(300px,1fr))', gap:22 }}>
            {FEATURES.map(f => (
              <div key={f.title} className="card" style={{ display:'flex', gap:16, alignItems:'flex-start', background:'var(--card2)' }}>
                <span style={{ fontSize:32, flexShrink:0 }}>{f.icon}</span>
                <div>
                  <h3 style={{ fontSize:15, fontWeight:700, marginBottom:6 }}>{f.title}</h3>
                  <p style={{ fontSize:13, color:'var(--muted)', lineHeight:1.65 }}>{f.desc}</p>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* ── STYLES ───────────────────────────────────────────────────────── */}
      <section style={{ padding:'80px 24px', maxWidth:1100, margin:'0 auto' }}>
        <h2 style={{ textAlign:'center', fontSize:36, fontWeight:800, marginBottom:10 }}>7 Stunning Styles</h2>
        <p style={{ textAlign:'center', color:'var(--muted)', marginBottom:48 }}>Pick your aesthetic, let AI do the rest</p>
        <div style={{ display:'flex', flexWrap:'wrap', gap:16, justifyContent:'center' }}>
          {STYLES.map(s => (
            <div key={s.id} className="card" style={{
              padding:'20px 30px', cursor:'pointer', textAlign:'center',
              border:`1px solid ${s.color}55`, transition:'all .2s',
            }}
              onMouseEnter={e => { e.currentTarget.style.transform='translateY(-4px)'; e.currentTarget.style.borderColor=s.color; }}
              onMouseLeave={e => { e.currentTarget.style.transform='none'; e.currentTarget.style.borderColor=s.color+'55'; }}
            >
              <div style={{ fontSize:14, fontWeight:700, color:s.color }}>{s.label}</div>
            </div>
          ))}
        </div>
      </section>

      {/* ── CTA ──────────────────────────────────────────────────────────── */}
      <section style={{
        padding:'100px 24px', textAlign:'center',
        background:'linear-gradient(135deg,rgba(124,58,237,.14) 0%,rgba(245,158,11,.09) 100%)',
      }}>
        <h2 style={{ fontSize:40, fontWeight:900, marginBottom:16 }}>Ready to Transform Your Space?</h2>
        <p style={{ fontSize:18, color:'var(--muted)', marginBottom:36 }}>
          Join homeowners transforming rooms with AI interior design
        </p>
        <Link to="/register" className="btn btn-primary btn-lg">🚀 Start Free — No Credit Card Needed</Link>
      </section>

      {/* Footer */}
      <footer style={{ borderTop:'1px solid var(--border)', padding:'28px 24px', textAlign:'center', color:'var(--muted)', fontSize:13 }}>
        © 2026 Customify — AI Interior Designer · Ch Koushik · K Surya Pavan · N Sai Ganesh · B Yuvaraj · Parul University
      </footer>
    </div>
  );
}
