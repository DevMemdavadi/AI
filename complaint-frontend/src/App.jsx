import './App.css'
import { Routes, Route, NavLink, Navigate, useNavigate } from 'react-router-dom'
import HomePage from './pages/HomePage'
import RegisterPage from './pages/RegisterPage'
import LoginPage from './pages/LoginPage'
import DashboardPage from './pages/DashboardPage'
import AddComplaintPage from './pages/AddComplaintPage'
import ProfilePage from './pages/ProfilePage'
import ContactUsPage from "./pages/ContactUsPage";
import { isLoggedIn, logout } from './utils/auth'
import Footer from "./pages/Footer";


function App() {
  const navigate = useNavigate()

  const handleLogout = () => {
    logout()
    navigate("/login")
    window.location.reload()
  }

  return (
    <>
      {/* Navbar */}
      <nav className="navbar navbar-expand-lg navbar-dark bg-primary shadow fixed-top"
        style={{ background: "linear-gradient(90deg, #0d6efd, #004aad)" }}>
        <div className="container">
          <NavLink className="navbar-brand fw-bold" to="/">Complaint System</NavLink>

          <button className="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNav">
            <span className="navbar-toggler-icon"></span>
          </button>

          <div className="collapse navbar-collapse" id="navbarNav">
            <ul className="navbar-nav ms-auto align-items-center">

              {!isLoggedIn() && (
                <>
                  <li className="nav-item">
                    <NavLink className="nav-link" to="/register">Register</NavLink>
                  </li>
                  <li className="nav-item">
                    <NavLink className="nav-link" to="/login">Login</NavLink>
                  </li>
                  <li className="nav-item">
                    <NavLink className="nav-link" to="/contact-us">Contact Us</NavLink>
                  </li>
                </>
              )}

              {isLoggedIn() && (
                <>
                  <li className="nav-item">
                    <NavLink className="nav-link" to="/profile">Profile</NavLink>
                  </li>

                  <li className="nav-item">
                    <NavLink className="nav-link" to="/add-complaint">Add Complaint</NavLink>
                  </li>

                  <li className="nav-item">
                    <NavLink className="nav-link" to="/dashboard">Check Status</NavLink>
                  </li>

                  <li className="nav-item">
                    <NavLink className="nav-link" to="/contact-us">Contact Us</NavLink>
                  </li>

                  <li className="nav-item">
                    <button className="btn btn-light btn-sm ms-3 fw-bold"
                      style={{ borderRadius: "20px" }}
                      onClick={handleLogout}>
                      Logout
                    </button>
                  </li>
                </>
              )}

            </ul>
          </div>
        </div>
      </nav>

      {/* Page Content Wrapper */}
      <div style={{ paddingTop: "90px" }}>
        <div className="container">
          <Routes>
            <Route path="/" element={<HomePage />} />

            <Route
              path="/register"
              element={!isLoggedIn() ? <RegisterPage /> : <Navigate to="/dashboard" />}
            />

            <Route
              path="/login"
              element={!isLoggedIn() ? <LoginPage /> : <Navigate to="/dashboard" />}
            />

            <Route
              path="/dashboard"
              element={isLoggedIn() ? <DashboardPage /> : <Navigate to="/login" />}
            />

            <Route
              path="/add-complaint"
              element={isLoggedIn() ? <AddComplaintPage /> : <Navigate to="/login" />}
            />

            <Route
              path="/profile"
              element={isLoggedIn() ? <ProfilePage /> : <Navigate to="/login" />}
            />

            <Route path="/contact-us" element={<ContactUsPage />} />
          </Routes>
        </div>
      </div>

      {/* ✅ Full Width Footer */}
      <Footer />
    </>
  )
}

export default App
