import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { FiPlus, FiTrash2 } from "react-icons/fi";
import api from "../../services/api";
import StatusBadge from "../../components/StatusBadge";
import Loading from "../../components/Loading";
import AlertMessage from "../../components/AlertMessage";

export default function Jobs() {
  const [jobs, setJobs] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [message, setMessage] = useState("");

  const loadJobs = () => {
    api.get("/jobs/mine").then((res) => {
      setJobs(res.data.data || []);
      setLoading(false);
    });
  };

  useEffect(() => {
    loadJobs();
  }, []);

  const handleDelete = async (jobId) => {
    if (!window.confirm("Are you sure you want to delete this job posting?")) return;
    try {
      await api.delete(`/jobs/${jobId}`);
      setMessage("Job deleted.");
      loadJobs();
    } catch (err) {
      setError(err.message || "Failed to delete job.");
    }
  };

  if (loading) return <Loading />;

  return (
    <div>
      <div className="d-flex justify-content-between align-items-center mb-4">
        <h4 className="fw-bold mb-0">My Job Postings</h4>
        <Link to="/recruiter/jobs/create" className="btn btn-primary d-flex align-items-center gap-1">
          <FiPlus /> Post a Job
        </Link>
      </div>

      <AlertMessage type="success" message={message} onClose={() => setMessage("")} />
      <AlertMessage type="danger" message={error} onClose={() => setError("")} />

      {jobs.length === 0 ? (
        <p className="text-muted">No jobs posted yet.</p>
      ) : (
        <div className="card-soft p-3">
          <table className="table align-middle mb-0">
            <thead>
              <tr><th>Title</th><th>Location</th><th>Deadline</th><th>Status</th><th></th></tr>
            </thead>
            <tbody>
              {jobs.map((j) => (
                <tr key={j._id}>
                  <td>{j.title}</td>
                  <td>{j.location}</td>
                  <td className="small text-muted">{j.deadline}</td>
                  <td><StatusBadge status={j.status} /></td>
                  <td>
                    <Link to={`/recruiter/applications?job=${j._id}`} className="btn btn-sm btn-outline-primary me-2">
                      Applications
                    </Link>
                    <button className="btn btn-sm btn-outline-danger" onClick={() => handleDelete(j._id)}>
                      <FiTrash2 />
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
