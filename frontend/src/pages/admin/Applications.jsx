import { useEffect, useState } from "react";
import api from "../../services/api";
import StatusBadge from "../../components/StatusBadge";
import Loading from "../../components/Loading";

export default function Applications() {
  const [applications, setApplications] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api.get("/admin/applications").then((res) => {
      setApplications(res.data.data || []);
      setLoading(false);
    });
  }, []);

  if (loading) return <Loading />;

  return (
    <div>
      <h4 className="fw-bold mb-4">All Applications</h4>
      {applications.length === 0 ? (
        <p className="text-muted">No applications yet.</p>
      ) : (
        <div className="card-soft p-3">
          <table className="table align-middle mb-0">
            <thead><tr><th>Student</th><th>Job</th><th>Applied</th><th>Status</th></tr></thead>
            <tbody>
              {applications.map((a) => (
                <tr key={a._id}>
                  <td>{a.student_name}</td>
                  <td>{a.job_title}</td>
                  <td className="small text-muted">{new Date(a.application_date).toLocaleDateString()}</td>
                  <td><StatusBadge status={a.status} /></td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
