import { useState } from "react";
import { registerUser } from "../services/api";
import "./register.css";

function RegisterPage() {
  const [formData, setFormData] = useState({
    name: "",
    email: "",
    contact: "",
    address: "",
    password: ""
  });
  const [loading, setLoading] = useState(false);
  const [success, setSuccess] = useState("");
  const [error, setError] = useState("");

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({ ...prev, [name]: value }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setSuccess("");
    setError("");
    try {
      const res = await registerUser(formData);
      setSuccess(res?.data?.message || "Registered successfully");
      setFormData({ name: "", email: "", contact: "", address: "", password: "" });
    } catch (err) {
      const data = err?.response?.data;
      if (typeof data === "string") setError(data);
      else if (data?.detail) setError(data.detail);
      else if (data)
        setError(Object.values(data).flat().join(" ") || "Registration failed");
      else setError("Registration failed");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="register-wrapper">
      <div className="container py-5">
        <div className="register-card">
          <h3 className="register-title">
            Create Your Account
          </h3>

          {success && <div className="alert alert-success">{success}</div>}
          {error && <div className="alert alert-danger">{error}</div>}

          <form onSubmit={handleSubmit}>
            <div className="form-group mb-3">
              <input
                type="text"
                name="name"
                placeholder="Username"
                className="form-control modern-input"
                value={formData.name}
                onChange={handleChange}
                required
              />
            </div>

            <div className="form-group mb-3">
              <input
                type="text"
                name="contact"
                placeholder="Contact Number"
                className="form-control modern-input"
                value={formData.contact}
                onChange={handleChange}
                required
              />
            </div>

            <div className="form-group mb-3">
              <input
                type="email"
                name="email"
                placeholder="Email Address"
                className="form-control modern-input"
                value={formData.email}
                onChange={handleChange}
                required
              />
            </div>

            <div className="form-group mb-3">
              <input
                type="password"
                name="password"
                placeholder="Password"
                className="form-control modern-input"
                value={formData.password}
                onChange={handleChange}
                required
              />
            </div>

            <div className="form-group mb-3">
              <textarea
                name="address"
                placeholder="Address"
                className="form-control modern-input textarea"
                value={formData.address}
                onChange={handleChange}
                required
              ></textarea>
            </div>

            <button
              type="submit"
              className="btn modern-btn w-100"
              disabled={loading}
            >
              {loading ? "Registering..." : "Sign Up Now"}
            </button>

            <p className="login-link-text">
              Already have an account?
              <a href="/login" className="login-link"> Login Here</a>
            </p>
          </form>
        </div>
      </div>
    </div>
  );
}

export default RegisterPage;
