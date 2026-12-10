import { Link } from "react-router-dom";
import { FiUser, FiBriefcase } from "react-icons/fi";

export default function Register() {
  return (
    <div className="d-flex align-items-center justify-content-center" style={{ minHeight: "100vh" }}>
      <div className="card-soft p-4" style={{ width: 440 }}>
        <h4 className="fw-bold text-center mb-1">🎓 Create an Account</h4>
        <p className="text-muted text-center small mb-4">Choose how you'd like to register</p>

        <Link to="/register/student" className="card-soft p-3 mb-3 d-flex align-items-center gap-3 text-decoration-none text-dark">
          <FiUser size={28} className="text-primary" />
          <div>
            <div className="fw-semibold">Register as Student</div>
            <div className="text-muted small">Find jobs, get AI resume analysis, and track placements.</div>
          </div>
        </Link>

        <Link to="/register/recruiter" className="card-soft p-3 d-flex align-items-center gap-3 text-decoration-none text-dark">
          <FiBriefcase size={28} className="text-primary" />
          <div>
            <div className="fw-semibold">Register as Recruiter</div>
            <div className="text-muted small">Post jobs and hire candidates with AI-assisted screening.</div>
          </div>
        </Link>

        <p className="text-center small mt-4 mb-0">
          Already have an account? <Link to="/login">Login</Link>
        </p>
      </div>
    </div>
  );
}
