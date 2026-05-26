import React, { createContext, useContext, useState, useEffect } from 'react';
import axios from 'axios';

const Ctx = createContext(null);

// Fix: use environment variable so Docker / production deployments work correctly.
// In dev, REACT_APP_API_URL is unset → falls back to '' (CRA proxy handles it).
// In Docker / prod, set REACT_APP_API_URL=http://backend:8000 (or your domain).
const API_BASE = process.env.REACT_APP_API_URL || '';
axios.defaults.baseURL = API_BASE;

export function AuthProvider({ children }) {
  const [user,    setUser]    = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const token = localStorage.getItem('cfy_token');
    if (token) {
      axios.defaults.headers.common['Authorization'] = `Bearer ${token}`;
      axios.get('/api/auth/me')
        .then(r => setUser(r.data))
        .catch(() => {
          localStorage.removeItem('cfy_token');
          delete axios.defaults.headers.common['Authorization'];
        })
        .finally(() => setLoading(false));
    } else {
      setLoading(false);
    }
  }, []);

  const login = async (email, password) => {
    const form = new URLSearchParams({ username: email, password });
    const r = await axios.post('/api/auth/login', form, {
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    });
    localStorage.setItem('cfy_token', r.data.access_token);
    axios.defaults.headers.common['Authorization'] = `Bearer ${r.data.access_token}`;
    setUser(r.data.user);
    return r.data.user;
  };

  const register = async (name, email, password) => {
    const r = await axios.post('/api/auth/register', { name, email, password });
    localStorage.setItem('cfy_token', r.data.access_token);
    axios.defaults.headers.common['Authorization'] = `Bearer ${r.data.access_token}`;
    setUser(r.data.user);
    return r.data.user;
  };

  const logout = () => {
    localStorage.removeItem('cfy_token');
    delete axios.defaults.headers.common['Authorization'];
    setUser(null);
  };

  return (
    <Ctx.Provider value={{ user, loading, login, register, logout }}>
      {children}
    </Ctx.Provider>
  );
}

export const useAuth = () => useContext(Ctx);
