import { useState } from "react";
import { Link } from "react-router-dom";

export default function Contact() {
  const [submitted, setSubmitted] = useState(false);
  const [form, setForm] = useState({ name: "", email: "", message: "" });

  const handleSubmit = (e) => {
    e.preventDefault();
    // No backend endpoint for contact messages in this academic project scope;
    // acknowledge locally so the form still gives clear feedback.
    setSubmitted(true);
  };

  return (
    <div className="container py-5" style={{ maxWidth: 600 }}>
      <Link to="/" className="btn btn-sm btn-outline-secondary mb-4">← Back to Home</Link>
      <h2 className="fw-bold mb-3">Contact the Placement Office</h2>
      {submitted ? (
        <div className="alert alert-success">
          Thank you, {form.name || "there"}! Your message has been noted. The placement
          office will get back to you shortly.
        </div>
      ) : (
        <form onSubmit={handleSubmit} className="card-soft p-4">
          <div className="mb-3">
            <label className="form-label">Name</label>
            <input
              className="form-control"
              value={form.name}
              onChange={(e) => setForm({ ...form, name: e.target.value })}
              required
            />
          </div>
          <div className="mb-3">
            <label className="form-label">Email</label>
            <input
              type="email"
              className="form-control"
              value={form.email}
              onChange={(e) => setForm({ ...form, email: e.target.value })}
              required
            />
          </div>
          <div className="mb-3">
            <label className="form-label">Message</label>
            <textarea
              className="form-control"
              rows="4"
              value={form.message}
              onChange={(e) => setForm({ ...form, message: e.target.value })}
              required
            />
          </div>
          <button className="btn btn-primary w-100" type="submit">Send Message</button>
        </form>
      )}
    </div>
  );
}
