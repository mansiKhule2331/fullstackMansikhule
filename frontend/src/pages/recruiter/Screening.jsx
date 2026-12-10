import { useEffect, useState } from "react";
import api from "../../services/api";
import Loading from "../../components/Loading";
import AlertMessage from "../../components/AlertMessage";

export default function Screening() {
  const [jobs, setJobs] = useState([]);
  const [selectedJob, setSelectedJob] = useState("");
  const [applications, setApplications] = useState([]);
  const [scores, setScores] = useState({});
  const [loading, setLoading] = useState(true);
  const [screening, setScreening] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    api.get("/jobs/mine").then((res) => {
      setJobs(res.data.data || []);
      setLoading(false);
    });
  }, []);

  const loadApplications = async (jobId) => {
    setSelectedJob(jobId);
    setScores({});
    if (!jobId) return;
    const res = await api.get(`/applications/job/${jobId}`);
    setApplications(res.data.data || []);
  };

  const runScreeningForAll = async () => {
    setScreening(true);
    setError("");
    const newScores = {};
    for (const app of applications) {
      try {
        const res = await api.post("/ai/resume-screen", { application_id: app._id });
        newScores[app._id] = res.data.data;
      } catch (err) {
        newScores[app._id] = { error: err.message || "No resume available" };
      }
    }
    setScores(newScores);
    setScreening(false);
  };

  if (loading) return <Loading />;

  return (
    <div>
      <h4 className="fw-bold mb-1">AI Resume Screening</h4>
      <p className="text-muted mb-4">
        An assistive candidate matching score based on TF-IDF and cosine similarity. This is
        not an automated hiring decision — always review candidates yourself before deciding.
      </p>
      <AlertMessage type="danger" message={error} onClose={() => setError("")} />

      <div className="card-soft p-4 mb-4">
        <div className="d-flex gap-2">
          <select className="form-select" value={selectedJob} onChange={(e) => loadApplications(e.target.value)}>
            <option value="">Select a job to screen candidates</option>
            {jobs.map((j) => <option key={j._id} value={j._id}>{j.title}</option>)}
          </select>
          <button className="btn btn-primary text-nowrap" onClick={runScreeningForAll} disabled={!selectedJob || screening || applications.length === 0}>
            {screening ? "Screening..." : "Run AI Screening"}
          </button>
        </div>
      </div>

      {selectedJob && applications.length === 0 && (
        <p className="text-muted">No applications for this job yet.</p>
      )}

      {applications.length > 0 && (
        <div className="row g-3">
          {applications.map((app) => {
            const s = scores[app._id];
            return (
              <div className="col-md-6" key={app._id}>
                <div className="card-soft p-3">
                  <h6 className="fw-bold mb-1">{app.student_name}</h6>
                  <div className="text-muted small mb-2">{app.student_email}</div>
                  {!s ? (
                    <p className="text-muted small mb-0">Run screening to see AI match score.</p>
                  ) : s.error ? (
                    <p className="text-danger small mb-0">{s.error}</p>
                  ) : (
                    <>
                      <div className="d-flex justify-content-between small mb-1">
                        <span>Overall Match</span><span className="fw-semibold">{s.overall_score}%</span>
                      </div>
                      <div className="progress progress-thin mb-3">
                        <div className="progress-bar bg-primary" style={{ width: `${s.overall_score}%` }}></div>
                      </div>
                      <div className="row small text-muted">
                        <div className="col-6">Skills: {s.skill_score}%</div>
                        <div className="col-6">Education: {s.education_score}%</div>
                        <div className="col-6">Projects: {s.project_score}%</div>
                        <div className="col-6">Experience: {s.experience_score}%</div>
                      </div>
                    </>
                  )}
                </div>
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
}
