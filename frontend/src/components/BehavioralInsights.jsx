import React, { useState } from 'react'
import axios from 'axios'

export default function BehavioralInsights({ user }) {
  const [formData, setFormData] = useState({
    trader_behavior: {
      win_rate: 0.58,
      avg_win: 150,
      avg_loss: 100,
      trades_per_week: 15,
      holding_time_avg_hours: 6
    }
  })
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const handleInputChange = (e) => {
    const { name, value } = e.target
    const field = name.split('.')[1]
    setFormData(prev => ({
      ...prev,
      trader_behavior: {
        ...prev.trader_behavior,
        [field]: parseFloat(value) || value
      }
    }))
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setLoading(true)
    setError('')
    setResult(null)

    try {
      const response = await axios.post('/api/v1/behavioral-insights', {
        trader_behavior: formData.trader_behavior,
        recent_trades: []
      })

      setResult(response.data)
    } catch (err) {
      setError(err.response?.data?.detail || 'Error analyzing behavior')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="card">
      <h2>🧠 Behavioral Insights</h2>
      
      <form onSubmit={handleSubmit}>
        <div className="form-group">
          <label>Win Rate (0-1)</label>
          <input
            type="number"
            name="trader_behavior.win_rate"
            value={formData.trader_behavior.win_rate}
            onChange={handleInputChange}
            min="0"
            max="1"
            step="0.01"
          />
        </div>

        <div className="form-group">
          <label>Average Win ($)</label>
          <input
            type="number"
            name="trader_behavior.avg_win"
            value={formData.trader_behavior.avg_win}
            onChange={handleInputChange}
            min="0"
          />
        </div>

        <div className="form-group">
          <label>Average Loss ($)</label>
          <input
            type="number"
            name="trader_behavior.avg_loss"
            value={formData.trader_behavior.avg_loss}
            onChange={handleInputChange}
            min="0"
          />
        </div>

        <div className="form-group">
          <label>Trades Per Week</label>
          <input
            type="number"
            name="trader_behavior.trades_per_week"
            value={formData.trader_behavior.trades_per_week}
            onChange={handleInputChange}
            min="0"
          />
        </div>

        <div className="form-group">
          <label>Avg Holding Time (hours)</label>
          <input
            type="number"
            name="trader_behavior.holding_time_avg_hours"
            value={formData.trader_behavior.holding_time_avg_hours}
            onChange={handleInputChange}
            min="0"
            step="0.5"
          />
        </div>

        <button 
          type="submit" 
          className="button"
          disabled={loading}
        >
          {loading ? '⏳ Analyzing...' : '🔍 Analyze Behavior'}
        </button>
      </form>

      {error && <div className="error">{error}</div>}

      {result && (
        <div className="results">
          <div className="result-item" style={{ gridColumn: '1 / -1' }}>
            <h3>📊 Performance Metrics</h3>
            {result.summary_metrics && Object.entries(result.summary_metrics).map(([key, value]) => (
              <p key={key}>
                <strong>{key.replace(/_/g, ' ')}:</strong> {typeof value === 'number' ? value.toFixed(2) : value}
              </p>
            ))}
          </div>

          <div className="result-item" style={{ gridColumn: '1 / -1' }}>
            <h3>💡 Insights</h3>
            {result.insights && result.insights.map((insight, i) => (
              <p key={i} style={{ marginBottom: '0.5rem' }}>{insight}</p>
            ))}
          </div>

          <div className="result-item" style={{ gridColumn: '1 / -1' }}>
            <h3>💬 Recommendation</h3>
            <p>{result.recommendation}</p>
          </div>
        </div>
      )}
    </div>
  )
}
