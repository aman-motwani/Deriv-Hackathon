import React, { useState, useEffect } from 'react'
import axios from 'axios'

export default function Dashboard({ user }) {
  const [stats, setStats] = useState({
    accountBalance: user.account_balance || 10000,
    totalPnL: user.total_pnl || 0,
    trades: 0,
    winRate: 0,
    watchedSymbols: ['EURUSD', 'GBPUSD', 'USDJPY']
  })
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    // Simulate loading stats
    setLoading(true)
    setTimeout(() => {
      setLoading(false)
    }, 500)
  }, [])

  const pnlPercentage = ((stats.totalPnL / stats.accountBalance) * 100).toFixed(2)
  const pnlColor = stats.totalPnL >= 0 ? '#22c55e' : '#ef4444'

  return (
    <div className="dashboard">
      <h2>📊 Dashboard</h2>

      {/* Stats Grid */}
      <div className="stats-grid">
        <div className="stat-card">
          <h3>Account Balance</h3>
          <p className="stat-value">${stats.accountBalance.toLocaleString()}</p>
          <p className="stat-label">Total Capital</p>
        </div>

        <div className="stat-card">
          <h3>Total P&L</h3>
          <p className="stat-value" style={{ color: pnlColor }}>
            {stats.totalPnL >= 0 ? '+' : ''}{stats.totalPnL.toFixed(2)}
          </p>
          <p className="stat-label">{pnlPercentage}% Return</p>
        </div>

        <div className="stat-card">
          <h3>Trades Taken</h3>
          <p className="stat-value">{stats.trades}</p>
          <p className="stat-label">Total Trades</p>
        </div>

        <div className="stat-card">
          <h3>Win Rate</h3>
          <p className="stat-value">{stats.winRate}%</p>
          <p className="stat-label">Success Rate</p>
        </div>
      </div>

      {/* Watched Symbols */}
      <div className="card">
        <h3>👀 Watched Symbols</h3>
        <div className="symbols-list">
          {stats.watchedSymbols.map((symbol, i) => (
            <div key={i} className="symbol-item">
              <span className="symbol">{symbol}</span>
              <button className="remove-btn">×</button>
            </div>
          ))}
          <div className="symbol-item add-symbol">
            <input type="text" placeholder="Add symbol..." />
            <button>+</button>
          </div>
        </div>
      </div>

      {/* Recent Activity */}
      <div className="card">
        <h3>📈 Recent Activity</h3>
        <div className="activity-list">
          <div className="activity-item">
            <span className="activity-type">Market Analysis</span>
            <span className="activity-time">2 hours ago</span>
          </div>
          <div className="activity-item">
            <span className="activity-type">Trade Opened</span>
            <span className="activity-time">1 day ago</span>
          </div>
          <div className="activity-item">
            <span className="activity-type">Trade Closed</span>
            <span className="activity-time">3 days ago</span>
          </div>
        </div>
      </div>

      {/* Quick Stats */}
      <div className="card">
        <h3>📊 Performance Metrics</h3>
        <div className="metrics-grid">
          <div className="metric">
            <label>Average Win</label>
            <p>$250.00</p>
          </div>
          <div className="metric">
            <label>Average Loss</label>
            <p>-$120.00</p>
          </div>
          <div className="metric">
            <label>Best Trade</label>
            <p>+$650.00</p>
          </div>
          <div className="metric">
            <label>Worst Trade</label>
            <p>-$350.00</p>
          </div>
          <div className="metric">
            <label>Trades/Week</label>
            <p>5.2</p>
          </div>
          <div className="metric">
            <label>Profit Factor</label>
            <p>1.87</p>
          </div>
        </div>
      </div>
    </div>
  )
}
