import { Link } from "react-router-dom";

export default function About() {
  return (
    <div className="container py-5">
      <Link to="/" className="btn btn-sm btn-outline-secondary mb-4">← Back to Home</Link>
      <h2 className="fw-bold mb-3">About This Project</h2>
      <p className="text-muted">
        The AI-Powered Student Placement Management Portal is a full-stack academic project
        designed to streamline the campus placement process for students, recruiters, and
        placement officers using a modern web stack combined with practical AI/NLP techniques.
      </p>
      <div className="row g-4 mt-3">
        <div className="col-md-6">
          <div className="card-soft p-4 h-100">
            <h6 className="fw-bold">Our Goal</h6>
            <p className="text-muted small mb-0">
              To reduce manual effort in resume screening, job matching, and interview
              scheduling by applying TF-IDF based similarity scoring and rule-based
              eligibility checks — while keeping the final hiring decision firmly with
              human recruiters and the placement office.
            </p>
          </div>
        </div>
        <div className="col-md-6">
          <div className="card-soft p-4 h-100">
            <h6 className="fw-bold">Technology</h6>
            <p className="text-muted small mb-0">
              Built with React, Flask, MongoDB, and scikit-learn. All AI features (resume
              parsing, screening, job recommendations, and preliminary interviews) run fully
              offline using classical NLP methods, so the project works without any external
              API keys.
            </p>
          </div>
        </div>
      </div>
    </div>
  );
}
