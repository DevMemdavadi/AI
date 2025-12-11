import { useState } from "react"
import { useNavigate } from "react-router-dom"
import { loginUser } from "../services/api"
import "./register.css"   // reuse same styles as Register

function LoginPage() {
  const navigate = useNavigate()

  const [email, setEmail] = useState("")
  const [password, setPassword] = useState("")
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState("")

  const handleSubmit = async (e) => {
    e.preventDefault()
    setLoading(true)
    setError("")

    try {
      const res = await loginUser({ email, password })
      const token = res?.data?.token
      const userId = res?.data?.user?.id

      if (token) localStorage.setItem("token", token)
      if (userId !== undefined && userId !== null) {
        localStorage.setItem("userId", String(userId))
      }

      navigate("/dashboard")
    } catch (err) {
      const data = err?.response?.data
      let msg = "Login failed"
      if (typeof data === "string") msg = data
      else if (data?.detail) msg = data.detail
      else if (data) msg = Object.values(data).flat().join(" ") || msg
      setError(msg)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="register-wrapper">
      <div className="container py-5">
        <div className="register-card">
          <h3 className="register-title">Welcome Back</h3>

          {error && <div className="alert alert-danger">{error}</div>}

          <form onSubmit={handleSubmit}>
            <div className="form-group mb-3">
              <input
                type="email"
                name="email"
                placeholder="Email Address"
                className="form-control modern-input"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                required
              />
            </div>

            <div className="form-group mb-4">
              <input
                type="password"
                name="password"
                placeholder="Password"
                className="form-control modern-input"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                required
              />
            </div>

            <button
              type="submit"
              className="btn modern-btn w-100"
              disabled={loading}
            >
              {loading ? "Logging in..." : "Login"}
            </button>

            <p className="login-link-text">
              Don&apos;t have an account?
              <a href="/register" className="login-link"> Register Here</a>
            </p>
          </form>
        </div>
      </div>
    </div>
  )
}

export default LoginPage
