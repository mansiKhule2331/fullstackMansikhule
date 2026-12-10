import { Link } from "react-router-dom";
import {
  FiCpu, FiTarget, FiMessageSquare, FiTrendingUp, FiUserCheck, FiBriefcase,
} from "react-icons/fi";

export default function Home() {
  return (
    <div>
      {/* Navbar */}
      <nav className="landing-navbar navbar navbar-expand-lg py-3 px-4 sticky-top">
        <div className="container">
          <Link className="navbar-brand fw-bold" to="/">
            🎓 AI Placement Portal
          </Link>
          <div className="ms-auto d-flex gap-2">
            <Link to="/login" className="btn btn-outline-primary">
              Login
            </Link>
            <Link to="/register" className="btn btn-primary">
              Get Started
            </Link>
          </div>
        </div>
      </nav>

      {/* Hero */}
      <section className="hero-section text-center">
        <div className="container">
          <h1 className="display-5 fw-bold mb-3">AI-Powered Student Placement Management Portal</h1>
          <p className="lead mb-4">Connect Students with the Right Career Opportunities</p>
          <div className="d-flex justify-content-center gap-3">
            <Link to="/register" className="btn btn-light btn-lg fw-semibold">
              Get Started
            </Link>
            <Link to="/login" className="btn btn-outline-light btn-lg">
              Login
            </Link>
          </div>
        </div>
      </section>

      {/* Stats */}
      <section className="py-4 bg-white border-bottom">
        <div className="container">
          <div className="row text-center">
            <div className="col-6 col-md-3 py-2">
              <div className="fw-bold fs-3 text-primary">500+</div>
              <div className="text-muted small">Students Placed</div>
            </div>
            <div className="col-6 col-md-3 py-2">
              <div className="fw-bold fs-3 text-primary">80+</div>
              <div className="text-muted small">Partner Companies</div>
            </div>
            <div className="col-6 col-md-3 py-2">
              <div className="fw-bold fs-3 text-primary">92%</div>
              <div className="text-muted small">Placement Rate</div>
            </div>
            <div className="col-6 col-md-3 py-2">
              <div className="fw-bold fs-3 text-primary">150+</div>
              <div className="text-muted small">Active Job Openings</div>
            </div>
          </div>
        </div>
      </section>

      {/* How it works */}
      <section className="py-5">
        <div className="container">
          <h2 className="section-title text-center">How It Works</h2>
          <div className="row g-4">
            {[
              { icon: <FiUserCheck />, title: "Build Your Profile", desc: "Register, complete your academic profile, and upload your resume." },
              { icon: <FiCpu />, title: "AI Resume Analysis", desc: "Our AI parses and scores your resume against real job requirements." },
              { icon: <FiTarget />, title: "Get Matched", desc: "Receive AI-powered job recommendations tailored to your skills." },
              { icon: <FiTrendingUp />, title: "Get Placed", desc: "Apply, interview, and track your placement journey end-to-end." },
            ].map((f) => (
              <div className="col-md-3" key={f.title}>
                <div className="card-soft p-4 h-100 text-center">
                  <div className="feature-icon-circle mx-auto">{f.icon}</div>
                  <h6 className="fw-bold">{f.title}</h6>
                  <p className="text-muted small mb-0">{f.desc}</p>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* AI Features */}
      <section className="py-5 bg-white">
        <div className="container">
          <h2 className="section-title text-center">Powered by AI</h2>
          <div className="row g-4">
            <div className="col-md-4">
              <div className="card-soft p-4 h-100">
                <div className="feature-icon-circle"><FiCpu /></div>
                <h6 className="fw-bold">AI Resume Screening</h6>
                <p className="text-muted small mb-0">
                  TF-IDF and cosine-similarity based matching gives recruiters an assistive
                  candidate score across skills, education, projects, and experience.
                </p>
              </div>
            </div>
            <div className="col-md-4">
              <div className="card-soft p-4 h-100">
                <div className="feature-icon-circle"><FiTarget /></div>
                <h6 className="fw-bold">Smart Job Recommendations</h6>
                <p className="text-muted small mb-0">
                  Students get ranked job suggestions based on skills, CGPA, projects,
                  and eligibility criteria — with clear reasons for every match.
                </p>
              </div>
            </div>
            <div className="col-md-4">
              <div className="card-soft p-4 h-100">
                <div className="feature-icon-circle"><FiMessageSquare /></div>
                <h6 className="fw-bold">AI Preliminary Interview</h6>
                <p className="text-muted small mb-0">
                  A built-in chatbot conducts a mock technical + HR interview and gives
                  instant feedback on technical, communication, and relevance scores.
                </p>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* For Students / Recruiters */}
      <section className="py-5">
        <div className="container">
          <div className="row g-4">
            <div className="col-md-6">
              <div className="card-soft p-4 h-100">
                <FiUserCheck size={32} className="text-primary mb-3" />
                <h5 className="fw-bold">For Students</h5>
                <p className="text-muted">
                  Manage your profile, upload your resume, discover AI-matched jobs, track
                  applications, practice with an AI interview, and follow your placement status —
                  all in one place.
                </p>
                <Link to="/register" className="btn btn-primary">Register as Student</Link>
              </div>
            </div>
            <div className="col-md-6">
              <div className="card-soft p-4 h-100">
                <FiBriefcase size={32} className="text-primary mb-3" />
                <h5 className="fw-bold">For Recruiters</h5>
                <p className="text-muted">
                  Post job openings, define eligibility, screen candidates with AI-assisted
                  matching, schedule interviews, and manage your entire hiring pipeline.
                </p>
                <Link to="/register" className="btn btn-outline-primary">Register as Recruiter</Link>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="bg-dark text-light py-4 text-center">
        <div className="container">
          <p className="mb-1 fw-semibold">🎓 AI Placement Portal</p>
          <p className="mb-0 small text-muted">
            An MCA final-year academic project · <Link to="/contact" className="text-light">Contact</Link> ·{" "}
            <Link to="/about" className="text-light">About</Link>
          </p>
        </div>
      </footer>
    </div>
  );
}
