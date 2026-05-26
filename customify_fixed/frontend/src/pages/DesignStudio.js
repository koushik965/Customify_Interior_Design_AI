import React, { useState, useCallback, useEffect } from 'react';
import { useDropzone } from 'react-dropzone';
import axios from 'axios';
import toast from 'react-hot-toast';

// Fix: use env variable instead of hardcoded localhost
const API = process.env.REACT_APP_API_URL || '';

const STYLES = [
  { id:'modern',       label:'Modern',       hint:'Clean lines, neutral palette' },
  { id:'minimalist',   label:'Minimalist',   hint:'Simple, uncluttered, zen' },
  { id:'bohemian',     label:'Bohemian',     hint:'Colorful, rattan, plants' },
  { id:'scandinavian', label:'Scandinavian', hint:'Light wood, hygge, cozy' },
  { id:'luxury',       label:'Luxury',       hint:'Marble, gold accents, velvet' },
  { id:'industrial',   label:'Industrial',   hint:'Exposed brick, metal, concrete' },
  { id:'rustic',       label:'Rustic',       hint:'Wood beams, stone, farmhouse' },
];

const ROOMS = [
  { id:'living_room',  label:'Living Room'  },
  { id:'bedroom',      label:'Bedroom'      },
  { id:'kitchen',      label:'Kitchen'      },
  { id:'dining_room',  label:'Dining Room'  },
  { id:'bathroom',     label:'Bathroom'     },
  { id:'home_office',  label:'Home Office'  },
];

export default function DesignStudio() {
  const [file,        setFile]        = useState(null);
  const [preview,     setPreview]     = useState(null);
  const [style,       setStyle]       = useState('modern');
  const [roomType,    setRoomType]    = useState('');
  const [loading,     setLoading]     = useState(false);
  const [result,      setResult]      = useState(null);
  const [activeTab,   setActiveTab]   = useState('design');
  const [budgetTier,  setBudgetTier]  = useState('mid_range');
  const [products,    setProducts]    = useState([]);
  const [prodLoading, setProdLoading] = useState(false);

  const onDrop = useCallback(files => {
    const f = files[0];
    if (!f) return;
    setFile(f);
    setPreview(URL.createObjectURL(f));
    setResult(null);
  }, []);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: { 'image/*': ['.jpg','.jpeg','.png','.webp'] },
    maxFiles: 1,
    maxSize: 10 * 1024 * 1024,
  });

  useEffect(() => {
    if (!result) return;
    fetchProducts(result.style, result.room_type, budgetTier);
  }, [result, budgetTier]);


  const fetchProducts = async (s, rt, budget) => {
    setProdLoading(true);
    try {
      const r = await axios.get('/api/products/recommendations', {
        params: { style: s, room_type: rt || 'living_room', budget: budget === 'mid_range' ? 'mid' : budget },
      });
      setProducts(r.data.products || []);
    } catch { setProducts([]); }
    finally { setProdLoading(false); }
  };

  const generate = async () => {
    if (!file) { toast.error('Please upload a room photo first'); return; }
    setLoading(true);
    setResult(null);
    const form = new FormData();
    form.append('file', file);
    form.append('style', style);
    if (roomType) form.append('room_type', roomType);
    try {
      const r = await axios.post('/api/design/generate', form);
      setResult(r.data);
      setActiveTab('design');
      toast.success('Design generated! 🎉');
    } catch (err) {
      toast.error(err?.response?.data?.detail || 'Generation failed. Please try again.');
    } finally { setLoading(false); }
  };

  const downloadBlueprint = async () => {
    if (!result) return;
    try {
      const r = await axios.get(`/api/blueprint/generate/${result.design_id}`, { responseType:'blob' });
      const url = URL.createObjectURL(new Blob([r.data], { type:'application/pdf' }));
      const a = document.createElement('a');
      a.href = url; a.download = `Customify_Blueprint_${result.design_id}.pdf`; a.click();
      URL.revokeObjectURL(url);  // Fix: clean up blob URL
      toast.success('Blueprint downloaded!');
    } catch { toast.error('Blueprint generation failed'); }
  };

  const TABS = [
    { id:'design',   label:'🎨 Design'   },
    { id:'cost',     label:'💰 Cost'     },
    { id:'products', label:'🛒 Products' },
  ];

  return (
    <div style={{ maxWidth:1280, margin:'0 auto', padding:'36px 24px' }} className="fade-in">
      <h1 style={{ fontSize:28, fontWeight:800, marginBottom:4 }}>🎨 Design Studio</h1>
      <p style={{ color:'var(--muted)', marginBottom:32 }}>Upload a room photo and watch AI transform it</p>

      <div style={{ display:'grid', gridTemplateColumns: result ? '1fr 1.15fr' : '1fr', gap:28 }}>

        {/* ── LEFT: Upload + Config ─────────────────────────────────────── */}
        <div style={{ display:'flex', flexDirection:'column', gap:18 }}>

          {/* Dropzone */}
          <div {...getRootProps()} style={{
            border:`2px dashed ${isDragActive ? 'var(--primary)' : 'var(--border)'}`,
            borderRadius:14, padding:28, textAlign:'center', cursor:'pointer',
            background: isDragActive ? 'rgba(124,58,237,.06)' : 'var(--card)',
            transition:'all .2s',
          }}>
            <input {...getInputProps()} />
            {preview ? (
              <div>
                <img src={preview} alt="preview" style={{
                  maxWidth:'100%', maxHeight:260, borderRadius:10, objectFit:'cover',
                }} />
                <p style={{ fontSize:12, color:'var(--muted)', marginTop:10 }}>
                  ✅ {file.name} · Click or drag to replace
                </p>
              </div>
            ) : (
              <>
                <div style={{ fontSize:48, marginBottom:10 }}>📸</div>
                <p style={{ fontSize:16, fontWeight:600, marginBottom:6 }}>
                  {isDragActive ? 'Drop it here!' : 'Upload Your Room Photo'}
                </p>
                <p style={{ fontSize:13, color:'var(--muted)' }}>
                  Drag & drop or click · JPEG, PNG, WebP · Max 10 MB
                </p>
              </>
            )}
          </div>

          {/* Style picker */}
          <div className="card">
            <div style={{ fontWeight:700, marginBottom:14, fontSize:15 }}>Choose Design Style</div>
            <div style={{ display:'grid', gridTemplateColumns:'repeat(4,1fr)', gap:9 }}>
              {STYLES.map(s => (
                <button key={s.id} onClick={()=>setStyle(s.id)} title={s.hint} style={{
                  padding:'9px 4px', borderRadius:9, border:'none', cursor:'pointer',
                  background: style===s.id ? 'rgba(124,58,237,.28)' : 'var(--card2)',
                  color: style===s.id ? 'var(--plight)' : 'var(--muted)',
                  fontWeight: style===s.id ? 700 : 400, fontSize:11.5, textAlign:'center',
                  outline: style===s.id ? '2px solid var(--primary)' : 'none',
                  transition:'all .15s',
                }}>{s.label}</button>
              ))}
            </div>
          </div>

          {/* Room type picker */}
          <div className="card">
            <div style={{ fontWeight:700, marginBottom:14, fontSize:15 }}>
              Room Type <span style={{ color:'var(--muted)', fontWeight:400 }}>(optional)</span>
            </div>
            <div style={{ display:'grid', gridTemplateColumns:'repeat(3,1fr)', gap:9 }}>
              {ROOMS.map(r => (
                <button key={r.id} onClick={()=>setRoomType(roomType===r.id?'':r.id)} style={{
                  padding:'9px 4px', borderRadius:9, border:'none', cursor:'pointer',
                  background: roomType===r.id ? 'rgba(245,158,11,.2)' : 'var(--card2)',
                  color: roomType===r.id ? 'var(--accent)' : 'var(--muted)',
                  fontWeight: roomType===r.id ? 700 : 400, fontSize:11.5, textAlign:'center',
                  outline: roomType===r.id ? '2px solid var(--accent)' : 'none',
                  transition:'all .15s',
                }}>{r.label}</button>
              ))}
            </div>
          </div>

          {/* Generate button */}
          <button className="btn btn-primary" disabled={!file || loading}
            onClick={generate}
            style={{ width:'100%', justifyContent:'center', fontSize:16, padding:'14px' }}>
            {loading
              ? <><div className="spinner"/>AI is designing your room…</>
              : '✨ Generate AI Design'}
          </button>

          {loading && (
            <div className="card" style={{ textAlign:'center', background:'var(--card2)' }}>
              <div style={{ fontSize:28, marginBottom:8 }}>🤖</div>
              <p style={{ fontWeight:600 }}>Analysing room & generating design…</p>
              <p style={{ fontSize:12, color:'var(--muted)', marginTop:4 }}>
                Detecting furniture · Applying {style} style · Estimating costs
              </p>
            </div>
          )}
        </div>

        {/* ── RIGHT: Results ────────────────────────────────────────────── */}
        {result && (
          <div className="fade-in">
            {/* Tabs */}
            <div style={{ display:'flex', gap:8, marginBottom:18 }}>
              {TABS.map(t => (
                <button key={t.id} onClick={()=>setActiveTab(t.id)} style={{
                  padding:'8px 16px', borderRadius:8, border:'none', cursor:'pointer',
                  background: activeTab===t.id ? 'var(--primary)' : 'var(--card2)',
                  color: activeTab===t.id ? '#fff' : 'var(--muted)',
                  fontWeight:600, fontSize:13, fontFamily:'inherit',
                }}>{t.label}</button>
              ))}
            </div>

            {/* DESIGN TAB */}
            {activeTab === 'design' && (
              <div style={{ display:'flex', flexDirection:'column', gap:14 }}>
                <div style={{ display:'grid', gridTemplateColumns:'1fr 1fr', gap:10 }}>
                  {[
                    { label:'Original',      src:`${API}${result.original_image}`,  color:'var(--muted)' },
                    { label:'✨ AI Redesign', src:`${API}${result.generated_image}`, color:'var(--plight)' },
                  ].map(img => (
                    <div key={img.label} className="card" style={{ padding:0, overflow:'hidden' }}>
                      <div style={{ padding:'6px 10px', fontSize:11, fontWeight:600,
                        color:img.color, background:'var(--card2)' }}>{img.label}</div>
                      <img src={img.src} alt={img.label}
                        style={{ width:'100%', height:200, objectFit:'cover', display:'block' }}
                        onError={e=>{ e.target.alt='Image not available'; e.target.style.minHeight='80px'; }} />
                    </div>
                  ))}
                </div>

                <div className="card">
                  <div style={{ fontWeight:700, marginBottom:12 }}>📐 Room Analysis</div>
                  <div style={{ display:'grid', gridTemplateColumns:'repeat(3,1fr)', gap:10, marginBottom:14 }}>
                    {[
                      ['Room Type', (result.room_type||'—').replace(/_/g,' ')],
                      ['Dimensions', `${result.dimensions?.width_m}m × ${result.dimensions?.height_m}m`],
                      ['Area', `${result.dimensions?.area_sqm} m²`],
                    ].map(([k,v])=>(
                      <div key={k} style={{ background:'var(--card2)', borderRadius:9, padding:'10px 8px', textAlign:'center' }}>
                        <div style={{ fontSize:10, color:'var(--muted)' }}>{k}</div>
                        <div style={{ fontSize:13, fontWeight:700, marginTop:3, textTransform:'capitalize' }}>{v}</div>
                      </div>
                    ))}
                  </div>
                  {result.detected_items?.length > 0 && (
                    <>
                      <div style={{ fontSize:12, color:'var(--muted)', marginBottom:8 }}>Detected furniture</div>
                      <div style={{ display:'flex', flexWrap:'wrap', gap:6 }}>
                        {result.detected_items.map(it=>(
                          <span key={it} className="badge badge-purple">{it}</span>
                        ))}
                      </div>
                    </>
                  )}
                </div>

                <button className="btn btn-outline" onClick={downloadBlueprint}
                  style={{ justifyContent:'center' }}>
                  📐 Download 2D Blueprint PDF
                </button>
              </div>
            )}

            {/* COST TAB */}
            {activeTab === 'cost' && result.cost_estimate && (
              <div style={{ display:'flex', flexDirection:'column', gap:14 }}>
                <div style={{ display:'grid', gridTemplateColumns:'repeat(3,1fr)', gap:10 }}>
                  {[
                    ['budget',    '🟢 Budget',    result.cost_estimate.totals?.budget?.label],
                    ['mid_range', '🟡 Mid-Range', result.cost_estimate.totals?.mid_range?.label],
                    ['premium',   '🔴 Premium',   result.cost_estimate.totals?.premium?.label],
                  ].map(([key, label, val]) => (
                    <div key={key} className="card" style={{
                      textAlign:'center', cursor:'pointer', padding:'14px 8px',
                      outline: budgetTier===key ? '2px solid var(--plight)' : 'none',
                      transition:'all .15s',
                    }} onClick={()=>setBudgetTier(key)}>
                      <div style={{ fontSize:18, marginBottom:4 }}>{label.split(' ')[0]}</div>
                      <div style={{ fontSize:11, color:'var(--muted)', marginBottom:6 }}>{label.slice(3)}</div>
                      <div style={{ fontSize:13, fontWeight:700, color:'var(--plight)' }}>{val}</div>
                    </div>
                  ))}
                </div>

                <div className="card">
                  <div style={{ fontWeight:700, marginBottom:12, fontSize:14 }}>
                    Itemised Breakdown — {budgetTier.replace('_','-')}
                  </div>
                  <div style={{ display:'flex', flexDirection:'column', gap:8 }}>
                    {result.cost_estimate.items?.map(item=>(
                      <div key={item.item} style={{
                        display:'flex', justifyContent:'space-between', alignItems:'center',
                        padding:'10px 12px', background:'var(--card2)', borderRadius:9,
                      }}>
                        <div>
                          <div style={{ fontSize:13, fontWeight:600, textTransform:'capitalize' }}>{item.item}</div>
                          <a href={item.buy_link} target="_blank" rel="noreferrer"
                            style={{ fontSize:11, color:'var(--plight)', textDecoration:'none' }}>
                            🛒 Shop Now →
                          </a>
                        </div>
                        <div style={{ fontSize:12, fontWeight:700, color:'var(--accent)', textAlign:'right' }}>
                          ₹{item[budgetTier]?.min?.toLocaleString('en-IN')} –<br/>
                          ₹{item[budgetTier]?.max?.toLocaleString('en-IN')}
                        </div>
                      </div>
                    ))}
                  </div>
                  <div style={{
                    marginTop:14, padding:'12px', background:'rgba(124,58,237,.12)',
                    borderRadius:9, textAlign:'center',
                  }}>
                    <div style={{ fontSize:11, color:'var(--muted)' }}>Total Estimated Cost</div>
                    <div style={{ fontSize:18, fontWeight:800, color:'var(--plight)', marginTop:3 }}>
                      {result.cost_estimate.totals?.[budgetTier]?.label}
                    </div>
                  </div>
                </div>

                <button className="btn btn-outline" onClick={downloadBlueprint}
                  style={{ justifyContent:'center' }}>
                  📐 Download 2D Blueprint PDF
                </button>
              </div>
            )}

            {/* PRODUCTS TAB */}
            {activeTab === 'products' && (
              <div style={{ display:'flex', flexDirection:'column', gap:12 }}>
                <div style={{ display:'flex', gap:8, flexWrap:'wrap' }}>
                  {[['budget','🟢 Budget'],['mid','🟡 Mid'],['premium','🔴 Premium']].map(([b,l])=>(
                    <button key={b} onClick={()=>setBudgetTier(b==='mid'?'mid_range':b)} style={{
                      padding:'6px 14px', borderRadius:8, border:'none', cursor:'pointer',
                      background: (budgetTier===b||budgetTier===`${b}_range`) ? 'var(--primary)' : 'var(--card2)',
                      color: (budgetTier===b||budgetTier===`${b}_range`) ? '#fff' : 'var(--muted)',
                      fontSize:12, fontWeight:600, fontFamily:'inherit',
                    }}>{l}</button>
                  ))}
                </div>

                {prodLoading ? (
                  <div style={{ textAlign:'center', padding:40 }}>
                    <div className="spinner" style={{ margin:'0 auto', width:28, height:28, borderWidth:3 }} />
                  </div>
                ) : products.length > 0 ? (
                  products.map((p,i)=>(
                    <div key={i} className="card" style={{ display:'flex', gap:12, alignItems:'center', padding:12 }}>
                      <img src={p.image_url} alt={p.name}
                        style={{ width:68, height:68, borderRadius:9, objectFit:'cover', background:'var(--card2)', flexShrink:0 }}
                        onError={e=>{ e.target.src=''; e.target.style.background='var(--border)'; }} />
                      <div style={{ flex:1, minWidth:0 }}>
                        <div style={{ fontSize:13, fontWeight:600, marginBottom:2 }}>{p.name}</div>
                        <div style={{ fontSize:11, color:'var(--muted)' }}>{p.category}</div>
                        <div style={{ fontSize:13, fontWeight:700, color:'var(--accent)', marginTop:3 }}>{p.price_label}</div>
                      </div>
                      <a href={p.buy_url} target="_blank" rel="noreferrer"
                        className="btn btn-primary btn-sm" style={{ flexShrink:0 }}>
                        {p.platform} →
                      </a>
                    </div>
                  ))
                ) : (
                  <p style={{ color:'var(--muted)', textAlign:'center', padding:24 }}>No products found for this filter.</p>
                )}
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
}
