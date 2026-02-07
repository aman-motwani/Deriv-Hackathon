import React, { useState } from 'react'
import axios from 'axios'

export default function MarketIntelligence({ user }) {
  const [formData, setFormData] = useState({
    instrument: 'EURUSD',
    timeframe: '1h',
    recent_data: []
  })
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [alerts, setAlerts] = useState(null)
  const [alertsLoading, setAlertsLoading] = useState(false)

  const generateSampleData = () => {
    // Generate 20 candles of sample OHLCV data
    const data = []
    let basePrice = 1.0950
    for (let i = 0; i < 20; i++) {
      const open = basePrice
      const close = basePrice + (Math.random() - 0.5) * 0.001
      const high = Math.max(open, close) + Math.random() * 0.001
      const low = Math.min(open, close) - Math.random() * 0.001
      const volume = Math.floor(Math.random() * 200000) + 50000
      
      data.push([i, open, high, low, close, volume])
      basePrice = close
    }
    return data
  }

  const handleInputChange = (e) => {
    const { name, value } = e.target
    setFormData(prev => ({
      ...prev,
      [name]: value
    }))
  }

  const handleGenerateSampleData = () => {
    const data = generateSampleData()
    setFormData(prev => ({
      ...prev,
      recent_data: data
    }))
    setError('')
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setLoading(true)
    setError('')
    setResult(null)

    try {
      const response = await axios.post('/api/v1/market-intelligence', {
        instrument: formData.instrument,
        timeframe: formData.timeframe,
        recent_data: formData.recent_data
      })

      setResult(response.data)
    } catch (err) {
      setError(err.response?.data?.detail || 'Error analyzing market data')
    } finally {
      setLoading(false)
    }
  }

  const handleCheckAlerts = async () => {
    if (!user || !user.id) {
      setError('User not authenticated')
      return
    }

    setAlertsLoading(true)
    setError('')
    setAlerts(null)

    try {
      const resp = await axios.get('/api/v1/market-alerts', {
        params: { 
          instrument: formData.instrument, 
          user_id: user.id,
          demo: formData.recent_data.length === 0
        }
      })
      setAlerts(resp.data)
    } catch (err) {
      setError(err.response?.data?.detail || 'Error fetching alerts')
    } finally {
      setAlertsLoading(false)
    }
  }

  return (
    <div className="card">
      <h2>📊 Market Intelligence</h2>
      
      <form onSubmit={handleSubmit}>
        <div className="form-group">
          <label>Instrument</label>
          <input
            type="text"
            name="instrument"
            value={formData.instrument}
            onChange={handleInputChange}
            placeholder="e.g., EURUSD, GBPUSD"
          />
        </div>

        <div className="form-group">
          <label>Timeframe</label>
          <select
            name="timeframe"
            value={formData.timeframe}
            onChange={handleInputChange}
          >
            <option value="5m">5 Minutes</option>
            <option value="15m">15 Minutes</option>
            <option value="1h">1 Hour</option>
            <option value="4h">4 Hours</option>
            <option value="1d">Daily</option>
          </select>
        </div>

        <button 
          type="button" 
          className="button"
          onClick={handleGenerateSampleData}
        >
          📈 Generate Sample Data
        </button>

        {formData.recent_data.length > 0 && (
          <p style={{ marginTop: '1rem', color: '#86efac' }}>
            ✓ {formData.recent_data.length} candles loaded
          </p>
        )}

        <button 
          type="submit" 
          className="button"
          disabled={loading || formData.recent_data.length === 0}
          style={{ marginTop: '1rem' }}
        >
          {loading ? '⏳ Analyzing...' : '🔍 Analyze Market'}
        </button>
        <button
          type="button"
          className="button"
          onClick={handleCheckAlerts}
          disabled={alertsLoading}
          style={{ marginLeft: '0.5rem', marginTop: '1rem' }}
        >
          {alertsLoading ? '⏳ Checking Alerts...' : '🚨 Check Alerts'}
        </button>
      </form>

      {error && <div className="error">{error}</div>}

      {result && (
        <div className="results">
          <div className="result-item">
            <h3>📈 Technical Indicators</h3>
            {result.technical_indicators && Object.entries(result.technical_indicators).map(([key, value]) => (
              <p key={key}><strong>{key}:</strong> {typeof value === 'number' ? value.toFixed(4) : value}</p>
            ))}
          </div>

          <div className="result-item">
            <h3>🎯 Patterns Detected</h3>
            {result.patterns && result.patterns.map((pattern, i) => (
              <p key={i}>• {pattern}</p>
            ))}
          </div>

          <div className="result-item">
            <h3>⚠️ Risk Assessment</h3>
            {result.risk_assessment && Object.entries(result.risk_assessment).map(([key, value]) => (
              <p key={key}><strong>{key}:</strong> {value}</p>
            ))}
          </div>

          <div className="result-item" style={{ gridColumn: '1 / -1' }}>
            <h3>💡 Analysis</h3>
            <p>{result.explanation}</p>
          </div>
        </div>
      )}
      {alerts && (
        <div className="card" style={{ marginTop: '1rem' }}>
          <h3>🚨 Real-time Alerts & Predictive Guidance</h3>

          <div style={{ marginBottom: '0.5rem' }}>
            <strong>Instrument:</strong> {alerts.instrument}
          </div>

          <div style={{ marginBottom: '0.5rem' }}>
            <strong>Current price:</strong> {alerts.current_price}
          </div>

          {alerts.alert && (
            <div style={{ background: '#ffe6e6', padding: '0.6rem', borderRadius: 6, marginBottom: '0.5rem' }}>
              <strong>{alerts.alert}</strong>
            </div>
          )}

          <div style={{ marginBottom: '0.5rem' }}>
            <strong>Change (1h):</strong> {alerts.percent_change_1h.toFixed(2)}% &nbsp; 
            <strong>Change (24h):</strong> {alerts.percent_change_24h.toFixed(2)}%
          </div>

          <div style={{ marginBottom: '0.5rem' }}>
            <h4>User behavior</h4>
            <p>In similar past situations you closed quickly <strong>{(alerts.user_behavior_rate*100 || 0).toFixed(1)}%</strong> of the time. ({alerts.user_behavior_counts.quick_close || 0}/{alerts.user_behavior_counts.total || 0})</p>
          </div>

          <div>
            <h4>Predictive guidance (open trades)</h4>
            {alerts.predictive_guidance && alerts.predictive_guidance.open_trades && alerts.predictive_guidance.open_trades.length > 0 ? (
              alerts.predictive_guidance.open_trades.map((g) => (
                <div key={g.trade_id} style={{ border: '1px solid #ddd', padding: '0.6rem', borderRadius: 6, marginBottom: '0.5rem' }}>
                  <p><strong>Trade #{g.trade_id}</strong></p>
                  <p>Entry: {g.entry_price} • Current: {g.current_price} • Drawdown: {g.drawdown_pct.toFixed(2)}%</p>
                  <p>Estimated recovery probability: {g.recovery_probability !== null ? (g.recovery_probability*100).toFixed(1) + '%' : 'N/A'} — {g.note}</p>
                </div>
              ))
            ) : (
              <p>No open trades or predictive data available.</p>
            )}
          </div>
        </div>
      )}
    </div>
  )
}
