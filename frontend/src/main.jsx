import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App.jsx'
import './App.css'
import axios from 'axios'

// Configure axios to use backend URL
axios.defaults.baseURL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
)
