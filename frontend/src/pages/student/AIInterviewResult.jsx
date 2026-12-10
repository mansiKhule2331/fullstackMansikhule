import { useLocation, useNavigate, Link } from "react-router-dom";
import { FiAward } from "react-icons/fi";

function ScoreBar({ label, value, color = "primary" }) {
  return (
    <div className="mb-3">
      <div className="d-flex justify-content-between small mb-1">
        <span>{label}</span>
        <span className="fw-semibold">{value}%</span>
      </div>
      <div className="progress progress-thin">
        <div className={`progress-bar bg-${color}`} style={{ width: `${value}%` }}></div>
      </div>
    </div>
  );
}

export default function AIInterviewResult() {
  const location = useLocation();
  const navigate = useNavigate();
  const report = location.state?.report;

  if (!report) {
    return (
      <div>
        <h4 className="fw-bold mb-3">No Interview Result Found</h4>
        <p className="text-muted">
          It looks like you navigated here directly. Please{" "}
          <Link to="/student/ai-interview">take an AI interview</Link> first.
        </p>
      </div>
    );
  }

  return (
    <div>
      <h4 className="fw-bold mb-1 d-flex align-items-center gap-2"><FiAward /> Interview Evaluation</h4>
      <p className="text-muted mb-4">{report.overall_feedback}</p>

      <div className="card-soft p-4 mb-4">
        <h2 className="fw-bold text-primary mb-3">{report.overall_score}% Overall Score</h2>
        <ScoreBar label="Technical Score" value={report.technical_score} color="primary" />
        <ScoreBar label="Communication Score" value={report.communication_score} color="info" />
        <ScoreBar label="Relevance Score" value={report.relevance_score} color="success" />
      </div>

      <div className="row g-3">
        <div className="col-md-6">
          <div className="card-soft p-3 h-100">
            <h6 className="fw-bold text-success">Strengths</h6>
            <ul className="small mb-0">
              {report.strengths.map((s, i) => <li key={i}>{s}</li>)}
            </ul>
          </div>
        </div>
        <div className="col-md-6">
          <div className="card-soft p-3 h-100">
            <h6 className="fw-bold text-warning">Areas for Improvement</h6>
            {report.areas_for_improvement.length === 0 ? (
              <p className="small text-muted mb-0">None — great job!</p>
            ) : (
              <ul className="small mb-0">
                {report.areas_for_improvement.map((s, i) => <li key={i}>{s}</li>)}
              </ul>
            )}
            {report.suggested_topics.length > 0 && (
              <>
                <h6 className="fw-bold small mt-3">Suggested Topics to Review</h6>
                <ul className="small mb-0">
                  {report.suggested_topics.map((s, i) => <li key={i}>{s}</li>)}
                </ul>
              </>
            )}
          </div>
        </div>
      </div>

      <button className="btn btn-outline-primary mt-4" onClick={() => navigate("/student/ai-interview")}>
        Take Another Practice Interview
      </button>
    </div>
  );
}
