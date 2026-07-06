import React from "react";
import { Link } from "react-router-dom";

export default function Home() {
  return (
    <div className="home-hero">
      <h1>SEBI Smart Investor AI Assistant</h1>
      <p>
        A multi-agent AI platform helping retail investors in India understand
        their portfolios, SEBI regulations, and market fundamentals — all in one
        place.
      </p>
      <div className="home-actions">
        <Link to="/signup" className="btn-primary">Get Started</Link>
        <Link to="/login" className="btn-secondary">Log In</Link>
      </div>
    </div>
  );
}
