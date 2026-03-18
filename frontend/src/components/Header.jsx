import { useState } from 'react';
import './Header.css';

export default function Header() {
  return (
    <header className="site-header">
      <div className="logo">FinArch Systems&trade;</div>
      <nav className="nav-links">
        <a href="#">Projects</a>
        <a href="#">Models</a>
        <a href="#">About</a>
      </nav>
      <button className="pill-btn">Access Terminal</button>
    </header>
  );
}
