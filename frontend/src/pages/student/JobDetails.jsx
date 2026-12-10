import { useEffect, useState } from "react";
import { useParams, useNavigate } from "react-router-dom";
import { FiMapPin, FiBriefcase, FiClock, FiDollarSign } from "react-icons/fi";
import api from "../../services/api";
import Loading from "../../components/Loading";
import AlertMessage from "../../components/AlertMessage";

export default function JobDetails() {
  const { jobId } = useParams();
  const navigate = useNavigate();
  const [job, setJob] = useState(null);
  const [loading, setLoading] = useState(true);
  const [eligibility, setEligibility] = useState(null);
  const [checking, setChecking] = useState(false);
  const [applying, setApplying] = useState(false);
  const [error, setError] = useState("");
  const [message, setMessage] = useState("");

  useEffect(() => {
    api.get(`/jobs/${jobId}`).then((res) => {
      setJob(res.data.data);
      setLoading(false);
    });
  }, [jobId]);

  const checkEligibility = async () => {
    setChecking(true);
    setError("");
    try {
      const res = await api.post(`/jobs/${jobId}/check-eligibility`);
      setEligibility(res.data.data);
    } catch (err) {
      setError(err.message || "Failed to check eligibility.");
    } finally {
      setChecking(false);
    }
  };

  const applyToJob = async () => {
    setApplying(true);
    setError("");
    try {
      await api.post("/applications", { job_id: jobId });
      setMessage("Application submitted successfully!");
      setTimeout(() => navigate("/student/applications"), 1500);
    } catch (err) {
      setError(err.message || "Failed to apply.");
    } finally {
      setApplying(false);
    }
  };

  if (loading) return <Loading />;
  if (!job) return <p className="text-muted">Job not found.</p>;

  return (
    <div>
      <button className="btn btn-sm btn-outline-secondary mb-3" onClick={() => navigate(-1)}>← Back</button>
      <AlertMessage type="danger" message={error} onClose={() => setError("")} />
      <AlertMessage type="success" message={message} onClose={() => setMessage("")} />

      <div className="card-soft p-4 mb-4">
        <h4 className="fw-bold mb-1">{job.title}</h4>
        <p className="text-muted mb-3">{job.company?.company_name}</p>

        <div className="d-flex flex-wrap gap-4 text-muted small mb-3">
          <span className="d-flex align-items-center gap-1"><FiMapPin /> {job.location}</span>
          <span className="d-flex align-items-center gap-1"><FiBriefcase /> {job.job_type}</span>
          <span className="d-flex align-items-center gap-1"><FiDollarSign /> {job.salary}</span>
          <span className="d-flex align-items-center gap-1"><FiClock /> Deadline: {job.deadline}</span>
        </div>

        <h6 className="fw-bold mt-4">Description</h6>
        <p>{job.description}</p>

        <h6 className="fw-bold mt-3">Required Skills</h6>
        <div className="mb-3">
          {job.required_skills?.map((s) => (
            <span key={s} className="badge bg-light text-dark border me-1 mb-1">{s}</span>
          ))}
        </div>

        <h6 className="fw-bold mt-3">Eligibility Criteria</h6>
        <ul className="text-muted small">
          {job.minimum_cgpa && <li>Minimum CGPA: {job.minimum_cgpa}</li>}
          {job.minimum_tenth && <li>Minimum 10th %: {job.minimum_tenth}</li>}
          {job.minimum_twelfth && <li>Minimum 12th %: {job.minimum_twelfth}</li>}
          <li>Backlogs allowed: {job.backlog_allowed ?? 0}</li>
          {job.qualification && <li>Qualification: {job.qualification}</li>}
        </ul>

        <div className="mt-4 d-flex gap-2">
          <button className="btn btn-outline-primary" onClick={checkEligibility} disabled={checking}>
            {checking ? "Checking..." : "Check Eligibility"}
          </button>
          {eligibility?.eligible && (
            <button className="btn btn-primary" onClick={applyToJob} disabled={applying}>
              {applying ? "Applying..." : "Apply Now"}
            </button>
          )}
        </div>

        {eligibility && (
          <div className={`alert mt-3 ${eligibility.eligible ? "alert-success" : "alert-warning"}`}>
            <strong>{eligibility.eligible ? "You are Eligible!" : "Not Eligible"}</strong>
            <div className="small mt-1">{eligibility.reason}</div>
          </div>
        )}
      </div>
    </div>
  );
}
