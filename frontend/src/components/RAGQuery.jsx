import React, { useState } from 'react'
import axios from 'axios'

export default function RAGQuery({ user }) {
  const [formData, setFormData] = useState({
    query: 'What are the key technical indicators for trading?',
    n_results: 3
  })
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const handleInputChange = (e) => {
    const { name, value } = e.target
    setFormData(prev => ({
      ...prev,
      [name]: name === 'n_results' ? parseInt(value) : value
    }))
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setLoading(true)
    setError('')
    setResult(null)

    try {
      const response = await axios.post('/api/v1/rag-query', {
        query: formData.query,
        n_results: formData.n_results
      })

      setResult(response.data)
    } catch (err) {
      setError(err.response?.data?.detail || 'Error querying RAG system')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="card">
      <h2>🔍 RAG Search & Learning</h2>
      <p style={{ marginBottom: '1rem', opacity: 0.8 }}>
        Search through trading documentation and get AI-powered answers using RAG (Retrieval-Augmented Generation)
      </p>
      
      <form onSubmit={handleSubmit}>
        <div className="form-group">
          <label>Your Question</label>
          <textarea
            name="query"
            value={formData.query}
            onChange={handleInputChange}
            placeholder="Ask anything about trading, strategies, risk management..."
            rows="3"
          ></textarea>
        </div>

        <div className="form-group">
          <label>Number of Relevant Sources</label>
          <input
            type="number"
            name="n_results"
            value={formData.n_results}
            onChange={handleInputChange}
            min="1"
            max="10"
          />
        </div>

        <button 
          type="submit" 
          className="button"
          disabled={loading}
        >
          {loading ? '⏳ Searching...' : '🔎 Search Documentation'}
        </button>
      </form>

      {error && <div className="error">{error}</div>}

      {result && (
        <div className="results">
          <div className="result-item" style={{ gridColumn: '1 / -1' }}>
            <h3>AI Answer</h3>
            <p style={{ fontSize: '1rem', lineHeight: '1.6' }}>
              {result.answer}
            </p>
          </div>

          <div className="result-item" style={{ gridColumn: '1 / -1' }}>
            <h3>📚 Sources Used</h3>
            {result.sources && result.sources.length > 0 ? (
              <ul style={{ paddingLeft: '1.5rem', opacity: 0.9 }}>
                {result.sources.map((source, i) => (
                  <li key={i} style={{ marginBottom: '0.5rem' }}>
                    {source}
                  </li>
                ))}
              </ul>
            ) : (
              <p>No sources found</p>
            )}
          </div>

          <div className="result-item" style={{ gridColumn: '1 / -1', background: 'rgba(34, 197, 94, 0.1)', borderColor: 'rgba(34, 197, 94, 0.3)' }}>
            <p style={{ fontSize: '0.9rem' }}>
              💡 <strong>Tip:</strong> Try asking questions about trading fundamentals, technical strategies, or risk management!
            </p>
          </div>
        </div>
      )}
    </div>
  )
}
