import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import api from "../../services/api";
import Loading from "../../components/Loading";

export default function Recommendations() {
  const [recommendations, setRecommendations] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const load = async () => {
      const profileRes = await api.get("/students/me");
      const res = await api.get(`/ai/job-recommendations/${profileRes.data.data._id}`);
      setRecommendations(res.data.data || []);
      setLoading(false);
    };
    load();
  }, []);

  if (loading) return <Loading />;

  return (
    <div>
      <h4 className="fw-bold mb-1">AI Job Recommendations</h4>
      <p className="text-muted mb-4">
        Ranked using your skills, CGPA, projects, and experience against open job postings.
      </p>

      {recommendations.length === 0 ? (
        <p className="text-muted">
          No recommendations yet. <Link to="/student/resume">Upload your resume</Link> to get started.
        </p>
      ) : (
        <div className="row g-3">
          {recommendations.map((rec) => (
            <div className="col-md-6" key={rec.job_id}>
              <div className="card-soft p-3 h-100">
                <div className="d-flex justify-content-between align-items-start mb-1">
                  <h6 className="fw-bold mb-0">{rec.title}</h6>
                  <span className={`badge ${rec.eligible ? "bg-success" : "bg-warning text-dark"}`}>
                    {rec.eligible ? "Eligible" : "Not Eligible"}
                  </span>
                </div>
                <div className="text-muted small mb-2">{rec.company_name}</div>

                <div className="mb-2">
                  <div className="d-flex justify-content-between small mb-1">
                    <span>Match Score</span>
                    <span className="fw-semibold">{rec.match_score}%</span>
                  </div>
                  <div className="progress progress-thin">
                    <div className="progress-bar bg-primary" style={{ width: `${rec.match_score}%` }}></div>
                  </div>
                </div>

                <p className="small text-muted mb-2">{rec.reason}</p>

                {rec.matching_skills?.length > 0 && (
                  <div className="mb-2">
                    <span className="small text-muted">Matching: </span>
                    {rec.matching_skills.map((s) => (
                      <span key={s} className="badge bg-success-subtle text-success border me-1">{s}</span>
                    ))}
                  </div>
                )}
                {rec.missing_skills?.length > 0 && (
                  <div className="mb-3">
                    <span className="small text-muted">Missing: </span>
                    {rec.missing_skills.map((s) => (
                      <span key={s} className="badge bg-danger-subtle text-danger border me-1">{s}</span>
                    ))}
                  </div>
                )}

                <Link to={`/student/jobs/${rec.job_id}`} className="btn btn-sm btn-outline-primary mt-auto">
                  View Job
                </Link>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
