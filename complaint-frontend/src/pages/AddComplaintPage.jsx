import React, { useEffect, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { getCategories, createComplaint } from '../services/api'

export default function AddComplaintPage() {
  const navigate = useNavigate()
  const [categories, setCategories] = useState([])
  const [category, setCategory] = useState('')
  const [message, setMessage] = useState('')
  const [loading, setLoading] = useState(false)
  const [success, setSuccess] = useState('')
  const [error, setError] = useState('')

  const userId = localStorage.getItem('userId')

  useEffect(() => {
    const fetchCategories = async () => {
      try {
        const res = await getCategories()
        setCategories(res?.data || [])
      } catch (err) {
        const data = err?.response?.data
        let msg = 'Failed to load categories'
        if (typeof data === 'string') msg = data
        else if (data?.detail) msg = data.detail
        else if (data) msg = Object.values(data).flat().join(' ') || msg
        setError(msg)
      }
    }
    fetchCategories()
  }, [])

  const handleSubmit = async (e) => {
    e.preventDefault()
    setLoading(true)
    setSuccess('')
    setError('')
    try {
      await createComplaint({ user: userId, category, message })
      setSuccess('✅ Your complaint has been submitted!')
      setCategory('')
      setMessage('')
    } catch (err) {
      const data = err?.response?.data
      let msg = 'Failed to submit complaint'
      if (typeof data === 'string') msg = data
      else if (data?.detail) msg = data.detail
      else if (data) msg = Object.values(data).flat().join(' ') || msg
      setError(msg)
    } finally {
      setLoading(false)
    }
  }

  if (!userId) {
    return (
      <div className="container py-4">
        <div className="card shadow-lg p-4 w-100">
          <h3 className="fw-bold text-primary mb-3">Add Complaint</h3>
          <div className="alert alert-warning text-center py-2">
            Please login first to continue.
          </div>
          <button
            className="btn btn-primary w-100 mt-2"
            onClick={() => navigate('/login')}
          >
            Go to Login
          </button>
        </div>
      </div>
    )
  }

  return (
    <div className="container py-4">
      <div className="card shadow-lg w-100 p-4">
        <div className="d-flex justify-content-between align-items-center mb-3">
          <h3 className="text-primary fw-bold mb-0">Add Complaint</h3>
          <button
            className="btn btn-outline-secondary btn-sm"
            onClick={() => navigate('/dashboard')}
          >
            ⬅ Back
          </button>
        </div>

        {success && (
          <div className="alert alert-success text-center py-2">
            {success}
          </div>
        )}

        {error && (
          <div className="alert alert-danger text-center py-2">
            {error}
          </div>
        )}

        <form onSubmit={handleSubmit} className="w-100">

          <div className="row">
            <div className="col-md-6 mb-3">
              <label htmlFor="category" className="fw-semibold">
                Select Category
              </label>
              <select
                id="category"
                name="category"
                className="form-select mt-1"
                value={category}
                onChange={(e) => setCategory(e.target.value)}
                required
              >
                <option value="" disabled>
                  -- Choose a category --
                </option>
                {categories.map((c) => (
                  <option key={c.id} value={c.id}>
                    {c.cname}
                  </option>
                ))}
              </select>
            </div>

            <div className="col-md-12 mb-3">
              <label htmlFor="message" className="fw-semibold">
                Complaint Message
              </label>
              <textarea
                id="message"
                name="message"
                className="form-control mt-1"
                rows={4}
                value={message}
                placeholder="Describe your issue clearly..."
                onChange={(e) => setMessage(e.target.value)}
                required
              />
            </div>
          </div>

          <button
            type="submit"
            className="btn btn-primary w-100 py-2 fw-semibold mt-2"
            disabled={loading}
          >
            {loading ? 'Submitting...' : 'Submit Complaint'}
          </button>
        </form>
      </div>
    </div>
  )
}
