import React, { useState, useEffect } from 'react'
import './App.css'
import logoImg from '../Logo.png'
import Login from './components/Login'
import Dashboard from './components/Dashboard'
import MarketIntelligence from './components/MarketIntelligence'
import BehavioralInsights from './components/BehavioralInsights'
import ContentGeneration from './components/ContentGeneration'
import RAGQuery from './components/RAGQuery'

function App() {
  const [user, setUser] = useState(null)
  const [activeTab, setActiveTab] = useState('dashboard')
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    // Check if user is logged in (from localStorage)
    const savedUser = localStorage.getItem('user')
    if (savedUser) {
      setUser(JSON.parse(savedUser))
    }
    setLoading(false)
  }, [])

  if (loading) {
    return <div className="loading">Loading...</div>
  }

  if (!user) {
    return <Login onLogin={setUser} />
  }

  return (
    <div className="app">
      <header className="header">
        <div className="container">
          <div className="header-content">
            <div className="logo-section">
              <img src={logoImg} alt="TradeWise AI Logo" className="logo-img" />
              <div>
                <h1>TradeWise AI</h1>
                <p className="tagline">Where Psychology Meets Market Intelligence</p>
              </div>
            </div>
            <div className="user-info">
              <span>Welcome, {user.username}</span>
              <button 
                className="logout-btn"
                onClick={() => {
                  localStorage.removeItem('user')
                  setUser(null)
                }}
              >
                Logout
              </button>
            </div>
          </div>
        </div>
      </header>

      <nav className="nav">
        <div className="container">
          <button 
            className={`nav-btn ${activeTab === 'dashboard' ? 'active' : ''}`}
            onClick={() => setActiveTab('dashboard')}
          >
            📊 Dashboard
          </button>
          <button 
            className={`nav-btn ${activeTab === 'market' ? 'active' : ''}`}
            onClick={() => setActiveTab('market')}
          >
            📈 Market Intelligence
          </button>
          <button 
            className={`nav-btn ${activeTab === 'behavioral' ? 'active' : ''}`}
            onClick={() => setActiveTab('behavioral')}
          >
            🧠 Behavioral Insights
          </button>
          <button 
            className={`nav-btn ${activeTab === 'content' ? 'active' : ''}`}
            onClick={() => setActiveTab('content')}
          >
            📱 Content Generation
          </button>
          <button 
            className={`nav-btn ${activeTab === 'rag' ? 'active' : ''}`}
            onClick={() => setActiveTab('rag')}
          >
            🔍 RAG Search
          </button>
        </div>
      </nav>

      <main className="main">
        <div className="container">
          {activeTab === 'dashboard' && <Dashboard user={user} />}
          {activeTab === 'market' && <MarketIntelligence user={user} />}
          {activeTab === 'behavioral' && <BehavioralInsights user={user} />}
          {activeTab === 'content' && <ContentGeneration user={user} />}
          {activeTab === 'rag' && <RAGQuery user={user} />}
        </div>
      </main>

      <footer className="footer">
        <p>TradeWise AI v2.0 | Enterprise Edition</p>
      </footer>
    </div>
  )
}

export default App
