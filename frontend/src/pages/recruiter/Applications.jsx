import { useEffect, useState } from "react";
import { useSearchParams, Link } from "react-router-dom";
import api from "../../services/api";
import StatusBadge from "../../components/StatusBadge";
import Loading from "../../components/Loading";
import AlertMessage from "../../components/AlertMessage";

const STATUS_OPTIONS = [
  "Applied", "Under Review", "Shortlisted", "Rejected",
  "Interview Scheduled", "Selected", "Not Selected",
];

export default function Applications() {
  const [searchParams] = useSearchParams();
  const jobFilter = searchParams.get("job");
  const [jobs, setJobs] = useState([]);
  const [applications, setApplications] = useState([]);
  const [loading, setLoading] = useState(true);
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  const loadApplications = async () => {
    setLoading(true);
    const myJobsRes = await api.get("/jobs/mine");
    const myJobs = myJobsRes.data.data || [];
    setJobs(myJobs);

    const targetJobs = jobFilter ? myJobs.filter((j) => j._id === jobFilter) : myJobs;
    let allApps = [];
    for (const job of targetJobs) {
      const appsRes = await api.get(`/applications/job/${job._id}`).catch(() => ({ data: { data: [] } }));
      allApps = allApps.concat((appsRes.data.data || []).map((a) => ({ ...a, job_title: job.title, job_id: job._id })));
    }
    setApplications(allApps);
    setLoading(false);
  };

  useEffect(() => {
    loadApplications();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [jobFilter]);

  const updateStatus = async (applicationId, status) => {
    try {
      await api.put(`/applications/${applicationId}/status`, { status });
      setMessage(`Application updated to "${status}".`);
      loadApplications();
    } catch (err) {
      setError(err.message || "Failed to update status.");
    }
  };

  if (loading) return <Loading />;

  return (
    <div>
      <h4 className="fw-bold mb-4">Applications {jobFilter && jobs.find((j) => j._id === jobFilter) ? `— ${jobs.find((j) => j._id === jobFilter).title}` : ""}</h4>
      <AlertMessage type="success" message={message} onClose={() => setMessage("")} />
      <AlertMessage type="danger" message={error} onClose={() => setError("")} />

      {applications.length === 0 ? (
        <p className="text-muted">No applications found.</p>
      ) : (
        <div className="card-soft p-3">
          <table className="table align-middle mb-0">
            <thead>
              <tr><th>Candidate</th><th>Job</th><th>Applied</th><th>Status</th><th>Action</th></tr>
            </thead>
            <tbody>
              {applications.map((a) => (
                <tr key={a._id}>
                  <td>
                    <Link to={`/recruiter/candidates/${a.student_id}`}>{a.student_name}</Link>
                    <div className="text-muted small">{a.student_email}</div>
                  </td>
                  <td>{a.job_title}</td>
                  <td className="small text-muted">{new Date(a.application_date).toLocaleDateString()}</td>
                  <td><StatusBadge status={a.status} /></td>
                  <td>
                    <select
                      className="form-select form-select-sm"
                      value={a.status}
                      onChange={(e) => updateStatus(a._id, e.target.value)}
                    >
                      {STATUS_OPTIONS.map((s) => <option key={s} value={s}>{s}</option>)}
                    </select>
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
