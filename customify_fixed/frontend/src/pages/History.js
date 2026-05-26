import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import axios from 'axios';
import toast from 'react-hot-toast';

// Fix: use env variable instead of hardcoded localhost
const API = process.env.REACT_APP_API_URL || '';

export default function History() {
  const [designs, setDesigns] = useState([]);
  const [loading, setLoading] = useState(true);

  const load = () =>
    axios.get('/api/design/history')
      .then(r => setDesigns(r.data))
      .catch(() => toast.error('Failed to load history'))
      .finally(() => setLoading(false));

  useEffect(() => { load(); }, []);


  const del = async id => {
    if (!window.confirm('Delete this design?')) return;
    try {
      await axios.delete(`/api/design/${id}`);
      setDesigns(prev => prev.filter(d => d.id !== id));
      toast.success('Design deleted');
    } catch { toast.error('Delete failed'); }
  };

  const blueprint = async id => {
    try {
      const r = await axios.get(`/api/blueprint/generate/${id}`, { responseType:'blob' });
      const url = URL.createObjectURL(new Blob([r.data], { type:'application/pdf' }));
      const a = document.createElement('a');
      a.href = url; a.download = `Customify_Blueprint_${id}.pdf`; a.click();
      URL.revokeObjectURL(url);  // Fix: clean up blob URL
      toast.success('Blueprint downloaded!');
    } catch { toast.error('Blueprint failed'); }
  };

  return (
    <div style={{ maxWidth:1100, margin:'0 auto', padding:'40px 24px' }} className="fade-in">
      <div style={{ display:'flex', justifyContent:'space-between', alignItems:'center', marginBottom:30 }}>
        <div>
          <h1 style={{ fontSize:28, fontWeight:800 }}>Design History</h1>
          <p style={{ color:'var(--muted)', marginTop:4 }}>{designs.length} design{designs.length!==1?'s':''} created</p>
        </div>
        <Link to="/studio" className="btn btn-primary">+ New Design</Link>
      </div>

      {loading ? (
        <div style={{ textAlign:'center', padding:60 }}>
          <div className="spinner" style={{ margin:'0 auto', width:36, height:36, borderWidth:3 }} />
        </div>
      ) : designs.length === 0 ? (
        <div className="card" style={{ textAlign:'center', padding:'60px 24px' }}>
          <div style={{ fontSize:64, marginBottom:16 }}>🎨</div>
          <h2 style={{ fontSize:20, fontWeight:700, marginBottom:8 }}>No designs yet</h2>
          <p style={{ color:'var(--muted)', marginBottom:24 }}>
            Upload your first room photo and let AI transform it!
          </p>
          <Link to="/studio" className="btn btn-primary">Create First Design</Link>
        </div>
      ) : (
        <div style={{ display:'grid', gridTemplateColumns:'repeat(auto-fill,minmax(310px,1fr))', gap:22 }}>
          {designs.map(d => (
            <div key={d.id} className="card" style={{ padding:0, overflow:'hidden' }}>
              <div style={{ display:'grid', gridTemplateColumns:'1fr 1fr', height:155 }}>
                {[
                  { src: d.original_image,  label:'Before',    bgColor:'rgba(0,0,0,.6)' },
                  { src: d.generated_image, label:'After ✨',  bgColor:'rgba(124,58,237,.75)' },
                ].map(img => (
                  <div key={img.label} style={{ position:'relative', overflow:'hidden', background:'var(--card2)' }}>
                    {img.src ? (
                      <img src={`${API}${img.src}`} alt={img.label}
                        style={{ width:'100%', height:'100%', objectFit:'cover' }}
                        onError={e=>e.target.style.display='none'} />
                    ) : (
                      <div style={{ width:'100%', height:'100%', display:'flex', alignItems:'center',
                        justifyContent:'center', color:'var(--muted)', fontSize:12 }}>
                        {d.status === 'processing' ? <div className="spinner"/> : 'Pending'}
                      </div>
                    )}
                    <div style={{
                      position:'absolute', bottom:4,
                      left: img.label==='Before'?4:'auto',
                      right: img.label==='Before'?'auto':4,
                      background:img.bgColor, color:'#fff',
                      fontSize:10, padding:'2px 7px', borderRadius:4,
                    }}>{img.label}</div>
                  </div>
                ))}
              </div>

              <div style={{ padding:'12px 14px' }}>
                <div style={{ display:'flex', justifyContent:'space-between', alignItems:'flex-start' }}>
                  <div>
                    <div style={{ fontSize:14, fontWeight:700, textTransform:'capitalize' }}>
                      {(d.room_type||'room').replace(/_/g,' ')} · {d.style}
                    </div>
                    <div style={{ fontSize:11, color:'var(--muted)', marginTop:2 }}>
                      {d.created_at
                        ? new Date(d.created_at).toLocaleDateString('en-IN',
                            { day:'numeric', month:'short', year:'numeric' })
                        : ''}
                    </div>
                  </div>
                  <span className={`badge ${d.status==='completed'?'badge-green':d.status==='failed'?'badge-red':'badge-amber'}`}>
                    {d.status}
                  </span>
                </div>

                {d.detected_items?.length > 0 && (
                  <div style={{ display:'flex', flexWrap:'wrap', gap:4, marginTop:8 }}>
                    {d.detected_items.slice(0,3).map(it=>(
                      <span key={it} className="badge badge-purple" style={{ fontSize:10 }}>{it}</span>
                    ))}
                    {d.detected_items.length > 3 && (
                      <span className="badge badge-purple" style={{ fontSize:10 }}>+{d.detected_items.length-3} more</span>
                    )}
                  </div>
                )}

                <div style={{ display:'flex', gap:8, marginTop:12 }}>
                  {d.status === 'completed' && (
                    <button className="btn btn-outline btn-sm" onClick={()=>blueprint(d.id)}
                      style={{ flex:1, justifyContent:'center' }}>
                      📐 Blueprint
                    </button>
                  )}
                  <button onClick={()=>del(d.id)} style={{
                    background:'rgba(239,68,68,.14)', color:'var(--red)',
                    border:'1px solid rgba(239,68,68,.28)',
                    padding:'6px 12px', borderRadius:8, cursor:'pointer',
                    fontSize:13, fontFamily:'inherit',
                  }}>🗑</button>
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
