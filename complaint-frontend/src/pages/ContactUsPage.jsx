import { useState } from "react";
import { sendContact } from "../services/api";

function ContactUsPage() {
  const [formData, setFormData] = useState({
    name: "",
    email: "",
    phone: "",
    message: ""
  });

  const [loading, setLoading] = useState(false);
  const [success, setSuccess] = useState("");
  const [error, setError] = useState("");

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setSuccess("");
    setError("");

    try {
      await sendContact(formData);
      setSuccess("✅ Message sent successfully!");
      setFormData({ name: "", email: "", phone: "", message: "" });
    } catch (err) {
      const data = err?.response?.data;
      let msg = "Submission failed";
      if (data) msg = Object.values(data).flat().join(" ");
      setError(msg);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container py-4">
      <div className="card shadow-lg w-100 p-4">

        <h3 className="fw-bold text-primary mb-3">Contact Us</h3>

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
              <label className="fw-semibold">Name</label>
              <input
                type="text"
                className="form-control mt-1"
                name="name"
                value={formData.name}
                onChange={handleChange}
                required
              />
            </div>

            <div className="col-md-6 mb-3">
              <label className="fw-semibold">Email</label>
              <input
                type="email"
                className="form-control mt-1"
                name="email"
                value={formData.email}
                onChange={handleChange}
                required
              />
            </div>

            <div className="col-md-6 mb-3">
              <label className="fw-semibold">Phone</label>
              <input
                type="text"
                className="form-control mt-1"
                name="phone"
                value={formData.phone}
                onChange={handleChange}
                required
              />
            </div>

            <div className="col-md-12 mb-3">
              <label className="fw-semibold">Message</label>
              <textarea
                className="form-control mt-1"
                name="message"
                rows="4"
                value={formData.message}
                onChange={handleChange}
                required
              />
            </div>
          </div>

          <button
            className="btn btn-primary w-100 py-2 fw-semibold mt-2"
            disabled={loading}
          >
            {loading ? "Sending..." : "Send Message"}
          </button>

        </form>
      </div>
    </div>
  );
}

export default ContactUsPage;
