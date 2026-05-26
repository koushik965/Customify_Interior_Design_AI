import React from 'react';
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import { Toaster } from 'react-hot-toast';
import { AuthProvider, useAuth } from './components/AuthContext';
import Navbar from './components/Navbar';
import Landing from './pages/Landing';
import Login from './pages/Login';
import Register from './pages/Register';
import Dashboard from './pages/Dashboard';
import DesignStudio from './pages/DesignStudio';
import History from './pages/History';

function Private({ children }) {
  const { user, loading } = useAuth();
  if (loading) return (
    <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'center', height: '100vh' }}>
      <div className="spinner" style={{ width: 36, height: 36, borderWidth: 3 }} />
    </div>
  );
  return user ? children : <Navigate to="/login" replace />;
}

function PublicOnly({ children }) {
  const { user, loading } = useAuth();
  if (loading) return null;
  return user ? <Navigate to="/dashboard" replace /> : children;
}

export default function App() {
  return (
    <AuthProvider>
      <BrowserRouter>
        <Toaster
          position="top-right"
          toastOptions={{
            style: { background: '#1e1e3a', color: '#e8e8f8', border: '1px solid #2a2a50' },
            success: { iconTheme: { primary: '#10b981', secondary: '#1e1e3a' } },
            error:   { iconTheme: { primary: '#ef4444', secondary: '#1e1e3a' } },
          }}
        />
        <Routes>
          <Route path="/" element={<><Navbar /><Landing /></>} />
          <Route path="/login"    element={<PublicOnly><Login /></PublicOnly>} />
          <Route path="/register" element={<PublicOnly><Register /></PublicOnly>} />
          <Route path="/dashboard" element={<Private><><Navbar /><Dashboard /></></Private>} />
          <Route path="/studio"    element={<Private><><Navbar /><DesignStudio /></></Private>} />
          <Route path="/history"   element={<Private><><Navbar /><History /></></Private>} />
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </BrowserRouter>
    </AuthProvider>
  );
}
