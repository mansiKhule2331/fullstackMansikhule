import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useAuth } from "../../context/AuthContext";
import AlertMessage from "../../components/AlertMessage";

export default function StudentRegister() {
  const { register } = useAuth();
  const navigate = useNavigate();
  const [form, setForm] = useState({
    name: "", email: "", password: "", roll_no: "", course: "MCA",
    department: "Computer Applications", academic_year: "", cgpa: "",
    tenth_percentage: "", twelfth_percentage: "", backlogs: 0, phone: "",
  });
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const update = (field) => (e) => setForm({ ...form, [field]: e.target.value });

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    setLoading(true);
    try {
      await register({ ...form, role: "student" });
      navigate("/login");
    } catch (err) {
      setError(err.message || "Registration failed.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="d-flex align-items-center justify-content-center py-5" style={{ minHeight: "100vh" }}>
      <div className="card-soft p-4" style={{ width: 520 }}>
        <h4 className="fw-bold text-center mb-1">Student Registration</h4>
        <p className="text-muted text-center small mb-4">Create your student account</p>
        <AlertMessage type="danger" message={error} onClose={() => setError("")} />
        <form onSubmit={handleSubmit}>
          <div className="row g-2">
            <div className="col-md-6">
              <label className="form-label">Full Name</label>
              <input className="form-control" value={form.name} onChange={update("name")} required />
            </div>
            <div className="col-md-6">
              <label className="form-label">Roll Number</label>
              <input className="form-control" value={form.roll_no} onChange={update("roll_no")} />
            </div>
            <div className="col-md-6">
              <label className="form-label">Email</label>
              <input type="email" className="form-control" value={form.email} onChange={update("email")} required />
            </div>
            <div className="col-md-6">
              <label className="form-label">Password</label>
              <input type="password" className="form-control" value={form.password} onChange={update("password")} required minLength={6} />
            </div>
            <div className="col-md-6">
              <label className="form-label">Department</label>
              <input className="form-control" value={form.department} onChange={update("department")} />
            </div>
            <div className="col-md-6">
              <label className="form-label">Academic Year</label>
              <input className="form-control" placeholder="e.g. 2024-2026" value={form.academic_year} onChange={update("academic_year")} />
            </div>
            <div className="col-md-4">
              <label className="form-label">CGPA</label>
              <input type="number" step="0.01" min="0" max="10" className="form-control" value={form.cgpa} onChange={update("cgpa")} />
            </div>
            <div className="col-md-4">
              <label className="form-label">10th %</label>
              <input type="number" step="0.01" min="0" max="100" className="form-control" value={form.tenth_percentage} onChange={update("tenth_percentage")} />
            </div>
            <div className="col-md-4">
              <label className="form-label">12th %</label>
              <input type="number" step="0.01" min="0" max="100" className="form-control" value={form.twelfth_percentage} onChange={update("twelfth_percentage")} />
            </div>
            <div className="col-md-6">
              <label className="form-label">Backlogs</label>
              <input type="number" min="0" className="form-control" value={form.backlogs} onChange={update("backlogs")} />
            </div>
            <div className="col-md-6">
              <label className="form-label">Phone</label>
              <input className="form-control" value={form.phone} onChange={update("phone")} />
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
