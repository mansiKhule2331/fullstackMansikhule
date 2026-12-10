import { useEffect, useState } from "react";
import api from "../../services/api";
import StatusBadge from "../../components/StatusBadge";
import Loading from "../../components/Loading";
import AlertMessage from "../../components/AlertMessage";

export default function Jobs() {
  const [jobs, setJobs] = useState([]);
  const [loading, setLoading] = useState(true);
  const [message, setMessage] = useState("");

  const load = () => {
    api.get("/admin/jobs").then((res) => {
      setJobs(res.data.data || []);
      setLoading(false);
    });
  };

  useEffect(() => { load(); }, []);

  const approve = async (id) => {
    await api.put(`/admin/jobs/${id}/approve`);
    setMessage("Job approved and published.");
    load();
  };

  const reject = async (id) => {
    await api.put(`/admin/jobs/${id}/reject`);
    setMessage("Job rejected.");
    load();
  };

  if (loading) return <Loading />;

  return (
    <div>
      <h4 className="fw-bold mb-4">Manage Jobs</h4>
      <AlertMessage type="success" message={message} onClose={() => setMessage("")} />

      <div className="card-soft p-3">
        <table className="table align-middle mb-0">
          <thead>
            <tr><th>Title</th><th>Company</th><th>Location</th><th>Deadline</th><th>Status</th><th>Actions</th></tr>
          </thead>
          <tbody>
            {jobs.map((j) => (
              <tr key={j._id}>
                <td>{j.title}</td>
                <td>{j.company_name}</td>
                <td>{j.location}</td>
                <td className="small text-muted">{j.deadline}</td>
                <td><StatusBadge status={j.status} /></td>
                <td>
                  {j.status === "pending" && (
                    <div className="d-flex gap-2">
                      <button className="btn btn-sm btn-outline-success" onClick={() => approve(j._id)}>Approve</button>
                      <button className="btn btn-sm btn-outline-danger" onClick={() => reject(j._id)}>Reject</button>
                    </div>
                  )}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
