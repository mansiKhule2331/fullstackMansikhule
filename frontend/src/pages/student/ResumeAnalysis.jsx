import { useEffect, useState } from "react";
import api from "../../services/api";
import Loading from "../../components/Loading";
import AlertMessage from "../../components/AlertMessage";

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

export default function ResumeAnalysis() {
  const [jobs, setJobs] = useState([]);
  const [selectedJob, setSelectedJob] = useState("");
  const [analysis, setAnalysis] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    api.get("/jobs").then((res) => setJobs(res.data.data || []));
  }, []);

  const runAnalysis = async () => {
    setLoading(true);
    setError("");
    try {
      const res = await api.post("/resume/analyze", selectedJob ? { job_id: selectedJob } : {});
      setAnalysis(res.data.data);
    } catch (err) {
      setError(err.message || "Failed to analyze resume.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <h4 className="fw-bold mb-4">AI Resume Analysis</h4>
      <AlertMessage type="danger" message={error} onClose={() => setError("")} />

      <div className="card-soft p-4 mb-4">
        <p className="text-muted small">
          Select a job to see how well your resume matches its requirements, or analyze
          generally without a specific job.
        </p>
        <div className="d-flex gap-2">
          <select className="form-select" value={selectedJob} onChange={(e) => setSelectedJob(e.target.value)}>
            <option value="">General Analysis (no specific job)</option>
            {jobs.map((j) => (
              <option key={j._id} value={j._id}>{j.title}</option>
            ))}
          </select>
          <button className="btn btn-primary text-nowrap" onClick={runAnalysis} disabled={loading}>
            {loading ? "Analyzing..." : "Run Analysis"}
          </button>
        </div>
      </div>

      {loading && <Loading />}

      {analysis && !loading && (
        <div className="card-soft p-4">
          <h6 className="fw-bold mb-1">Overall Match: {analysis.overall_score}%</h6>
          <p className="text-muted small mb-4">
            This is an AI-assisted match score to help guide your applications — it is not a
            guarantee of selection.
          </p>

          <ScoreBar label="Skill Match" value={analysis.skill_score} color="primary" />
          <ScoreBar label="Education Match" value={analysis.education_score} color="info" />
          <ScoreBar label="Project Match" value={analysis.project_score} color="success" />
          <ScoreBar label="Experience Match" value={analysis.experience_score} color="warning" />

          <div className="row mt-4">
            <div className="col-md-6">
              <h6 className="fw-bold small">Matching Skills</h6>
              {analysis.matching_skills.length === 0 ? (
                <p className="text-muted small">None</p>
              ) : (
                analysis.matching_skills.map((s) => (
                  <span key={s} className="badge bg-success-subtle text-success border me-1 mb-1">{s}</span>
                ))
              )}
            </div>
            <div className="col-md-6">
              <h6 className="fw-bold small">Missing Skills</h6>
              {analysis.missing_skills.length === 0 ? (
                <p className="text-muted small">None — great match!</p>
              ) : (
                analysis.missing_skills.map((s) => (
                  <span key={s} className="badge bg-danger-subtle text-danger border me-1 mb-1">{s}</span>
                ))
              )}
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
