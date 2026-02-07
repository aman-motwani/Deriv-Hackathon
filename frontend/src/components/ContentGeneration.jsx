import React, { useState } from 'react'
import axios from 'axios'

export default function ContentGeneration({ user }) {
  const [formData, setFormData] = useState({
    market_context: 'EURUSD breaks above 1.1050 after strong NFP data',
    sentiment: 'bullish',
    tone: 'educational',
    platform: 'twitter'
  })
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const handleInputChange = (e) => {
    const { name, value } = e.target
    setFormData(prev => ({
      ...prev,
      [name]: value
    }))
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setLoading(true)
    setError('')
    setResult(null)

    try {
      const response = await axios.post('/api/v1/generate-content', formData)
      setResult(response.data)
    } catch (err) {
      setError(err.response?.data?.detail || 'Error generating content')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="card">
      <h2>📱 Content Generation</h2>
      
      <form onSubmit={handleSubmit}>
        <div className="form-group">
          <label>Market Context</label>
          <textarea
            name="market_context"
            value={formData.market_context}
            onChange={handleInputChange}
            placeholder="Describe the market situation..."
            rows="3"
          ></textarea>
        </div>

        <div className="form-group">
          <label>Sentiment</label>
          <select
            name="sentiment"
            value={formData.sentiment}
            onChange={handleInputChange}
          >
            <option value="bullish">Bullish</option>
            <option value="bearish">Bearish</option>
            <option value="neutral">Neutral</option>
          </select>
        </div>

        <div className="form-group">
          <label>Tone</label>
          <select
            name="tone"
            value={formData.tone}
            onChange={handleInputChange}
          >
            <option value="educational">Educational</option>
            <option value="analytical">Analytical</option>
            <option value="motivational">Motivational</option>
            <option value="alert">Alert</option>
          </select>
        </div>

        <div className="form-group">
          <label>Platform</label>
          <select
            name="platform"
            value={formData.platform}
            onChange={handleInputChange}
          >
            <option value="twitter">Twitter</option>
            <option value="linkedin">LinkedIn</option>
            <option value="instagram">Instagram</option>
          </select>
        </div>

        <button 
          type="submit" 
          className="button"
          disabled={loading}
        >
          {loading ? '⏳ Generating...' : '✨ Generate Content'}
        </button>
      </form>

      {error && <div className="error">{error}</div>}

      {result && (
        <div className="results">
          <div className="result-item" style={{ gridColumn: '1 / -1' }}>
            <h3>📝 Generated Content</h3>
            <p style={{ fontSize: '1rem', lineHeight: '1.6', marginBottom: '1rem' }}>
              {result.content}
            </p>
            <p style={{ opacity: 0.7 }}>
              <strong>Character Count:</strong> {result.character_count}
            </p>
          </div>

          <div className="result-item">
            <h3>🎯 Platform</h3>
            <p><strong>Platform:</strong> {result.platform}</p>
            <p><strong>Tone:</strong> {result.tone}</p>
            <p><strong>Sentiment:</strong> {result.sentiment}</p>
          </div>

          <div className="result-item">
            <h3>🏷️ Hashtags</h3>
            <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.5rem' }}>
              {result.hashtags && result.hashtags.map((tag, i) => (
                <span key={i} style={{ 
                  background: 'rgba(102, 126, 234, 0.3)',
                  padding: '0.25rem 0.5rem',
                  borderRadius: '4px',
                  fontSize: '0.85rem'
                }}>
                  {tag}
                </span>
              ))}
            </div>
          </div>
        </div>
      )}
    </div>
  )
}
