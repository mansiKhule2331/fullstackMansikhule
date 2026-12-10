import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useAuth } from "../../context/AuthContext";
import AlertMessage from "../../components/AlertMessage";

export default function RecruiterRegister() {
  const { register } = useAuth();
  const navigate = useNavigate();
  const [form, setForm] = useState({
    name: "", email: "", password: "", company_name: "", industry: "",
    location: "", website: "", phone: "", description: "",
  });
  const [error, setError] = useState("");
  const [info, setInfo] = useState("");
  const [loading, setLoading] = useState(false);

  const update = (field) => (e) => setForm({ ...form, [field]: e.target.value });

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    setLoading(true);
    try {
      await register({ ...form, role: "recruiter" });
      setInfo("Registration submitted! Your company must be approved by the placement office before you can post jobs. You can log in now.");
      setTimeout(() => navigate("/login"), 2500);
    } catch (err) {
      setError(err.message || "Registration failed.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="d-flex align-items-center justify-content-center py-5" style={{ minHeight: "100vh" }}>
      <div className="card-soft p-4" style={{ width: 520 }}>
        <h4 className="fw-bold text-center mb-1">Recruiter Registration</h4>
        <p className="text-muted text-center small mb-4">Create your company account</p>
        <AlertMessage type="danger" message={error} onClose={() => setError("")} />
        <AlertMessage type="success" message={info} onClose={() => setInfo("")} />
        <form onSubmit={handleSubmit}>
          <div className="row g-2">
            <div className="col-md-6">
              <label className="form-label">Contact Person Name</label>
              <input className="form-control" value={form.name} onChange={update("name")} required />
            </div>
            <div className="col-md-6">
              <label className="form-label">Company Name</label>
              <input className="form-control" value={form.company_name} onChange={update("company_name")} required />
            </div>
            <div className="col-md-6">
              <label className="form-label">Work Email</label>
              <input type="email" className="form-control" value={form.email} onChange={update("email")} required />
            </div>
            <div className="col-md-6">
              <label className="form-label">Password</label>
              <input type="password" className="form-control" value={form.password} onChange={update("password")} required minLength={6} />
            </div>
            <div className="col-md-6">
              <label className="form-label">Industry</label>
              <input className="form-control" value={form.industry} onChange={update("industry")} />
            </div>
            <div className="col-md-6">
              <label className="form-label">Location</label>
              <input className="form-control" value={form.location} onChange={update("location")} />
            </div>
            <div className="col-md-6">
              <label className="form-label">Website</label>
              <input className="form-control" value={form.website} onChange={update("website")} />
            </div>
            <div className="col-md-6">
              <label className="form-label">Phone</label>
              <input className="form-control" value={form.phone} onChange={update("phone")} />
            </div>
            <div className="col-12">
              <label className="form-label">Company Description</label>
              <textarea className="form-control" rows="2" value={form.description} onChange={update("description")} />
            </div>
          </div>
          <button className="btn btn-primary w-100 mt-3" type="submit" disabled={loading}>
            {loading ? "Creating account..." : "Register"}
          </button>
        </form>
        <p className="text-center small mt-3 mb-0">
          Already have an account? <Link to="/login">Login</Link>
        </p>
      </div>
    </div>
  );
}
