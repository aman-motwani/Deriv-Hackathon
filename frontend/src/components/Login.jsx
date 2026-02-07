import React, { useState } from 'react'
import axios from 'axios'

export default function Login({ onLogin }) {
  const [isSignup, setIsSignup] = useState(false)
  const [formData, setFormData] = useState({
    username: '',
    email: '',
    password: ''
  })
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

    try {
      const endpoint = isSignup ? '/auth/signup' : '/auth/login'
      const response = await axios.post(endpoint, formData)
      
      localStorage.setItem('user', JSON.stringify(response.data))
      onLogin(response.data)
    } catch (err) {
      setError(err.response?.data?.detail || 'Authentication failed')
       console.error('Auth error:', {
         status: err.response?.status,
         detail: err.response?.data?.detail,
         message: err.message,
         url: err.config?.url,
         fullResponse: err.response?.data
       })
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="login-container">
      <div className="login-box">
        <h1>TradeWise AI</h1>
        <p className="subtitle">Professional Trading Intelligence Platform</p>
        
        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label>Username</label>
            <input
              type="text"
              name="username"
              value={formData.username}
              onChange={handleInputChange}
              placeholder="Enter username"
              required
            />
          </div>

          {isSignup && (
            <div className="form-group">
              <label>Email</label>
              <input
                type="email"
                name="email"
                value={formData.email}
                onChange={handleInputChange}
                placeholder="Enter email"
                required
              />
            </div>
          )}

          <div className="form-group">
            <label>Password</label>
            <input
              type="password"
              name="password"
              value={formData.password}
              onChange={handleInputChange}
              placeholder="Enter password"
              required
            />
          </div>

          {error && <div className="error">{error}</div>}

          <button type="submit" className="button" disabled={loading}>
            {loading ? '⏳ Loading...' : (isSignup ? '📝 Sign Up' : '🔓 Login')}
          </button>
        </form>

        <div className="auth-toggle">
          <p>
            {isSignup ? 'Already have an account?' : "Don't have an account?"}
            <button
              type="button"
              className="toggle-btn"
              onClick={() => {
                setIsSignup(!isSignup)
                setError('')
              }}
            >
              {isSignup ? 'Login' : 'Sign Up'}
            </button>
          </p>
        </div>

        <div className="demo-info">
          <h3>Demo Credentials</h3>
          <p><strong>Username:</strong> trader</p>
          <p><strong>Password:</strong> demo123</p>
        </div>
      </div>
    </div>
  )
}
