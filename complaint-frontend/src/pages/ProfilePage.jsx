import { useEffect, useState } from "react"
import { getUserProfile, updateUserProfile } from "../services/api"
import { isLoggedIn } from "../utils/auth"
import { Navigate } from "react-router-dom"

function ProfilePage() {
  if (!isLoggedIn()) return <Navigate to="/login" />

  const userId = localStorage.getItem("userId")
  const [formData, setFormData] = useState({
    name: "",
    contact: "",
    address: "",
    password: ""
  })

  const [loading, setLoading] = useState(true)
  const [saving, setSaving] = useState(false)
  const [success, setSuccess] = useState("")
  const [error, setError] = useState("")

  useEffect(() => {
    getUserProfile(userId)
      .then(res => {
        setFormData({
          name: res.data.name,
          contact: res.data.contact,
          address: res.data.address,
          password: ""
        })
      })
      .catch(() => setError("Failed to load profile"))
      .finally(() => setLoading(false))
  }, [userId])

  const handleChange = (e) => {
    const { name, value } = e.target
    setFormData(prev => ({ ...prev, [name]: value }))
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setSaving(true)
    setSuccess("")
    setError("")

    try {
      await updateUserProfile(userId, formData)
      setSuccess("✅ Profile updated successfully!")
    } catch (err) {
      const data = err?.response?.data
      let msg = "Update failed"
      if (typeof data === "string") msg = data
      else if (data) msg = Object.values(data).flat().join(" ")
      setError(msg)
    } finally {
      setSaving(false)
    }
  }

  if (loading)
    return (
      <div className="container py-4 text-center">
        <div className="spinner-border mb-2"></div>
        <p>Loading profile...</p>
      </div>
    )

  return (
    <div className="container py-4">
      <div className="card shadow-lg w-100 p-4">

        <h3 className="fw-bold text-primary mb-3">My Profile</h3>

        {success && (
          <div className="alert alert-success py-2 text-center">
            {success}
          </div>
        )}

        {error && (
          <div className="alert alert-danger py-2 text-center">
            {error}
          </div>
        )}

        <form onSubmit={handleSubmit} className="w-100">
          <div className="row">
            <div className="col-md-6 mb-3">
              <label className="fw-semibold">Full Name</label>
              <input
                type="text"
                name="name"
                className="form-control mt-1"
                value={formData.name}
                onChange={handleChange}
                required
              />
            </div>

            <div className="col-md-6 mb-3">
              <label className="fw-semibold">Contact Number</label>
              <input
                type="text"
                name="contact"
                className="form-control mt-1"
                value={formData.contact}
                onChange={handleChange}
                required
              />
            </div>

            <div className="col-md-12 mb-3">
              <label className="fw-semibold">Address</label>
              <input
                type="text"
                name="address"
                className="form-control mt-1"
                value={formData.address}
                onChange={handleChange}
                required
              />
            </div>

            <div className="col-md-12 mb-3">
              <label className="fw-semibold">Password (optional)</label>
              <input
                type="password"
                name="password"
                className="form-control mt-1"
                value={formData.password}
                onChange={handleChange}
                placeholder="Leave blank to keep existing password"
              />
            </div>
          </div>

          <button
            type="submit"
            className="btn btn-primary w-100 py-2 fw-semibold mt-2"
            disabled={saving}
          >
            {saving ? "Saving..." : "Update Profile"}
          </button>
        </form>
      </div>
    </div>
  )
}

export default ProfilePage
