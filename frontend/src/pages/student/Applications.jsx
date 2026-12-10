import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import api from "../../services/api";
import StatusBadge from "../../components/StatusBadge";
import Loading from "../../components/Loading";

export default function Applications() {
  const [applications, setApplications] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const load = async () => {
      const profileRes = await api.get("/students/me");
      const res = await api.get(`/applications/student/${profileRes.data.data._id}`);
      setApplications(res.data.data || []);
      setLoading(false);
    };
    load();
  }, []);

  if (loading) return <Loading />;

  return (
    <div>
      <h4 className="fw-bold mb-4">My Applications</h4>

      {applications.length === 0 ? (
        <p className="text-muted">
          You haven't applied to any jobs yet. <Link to="/student/jobs">Browse jobs</Link>.
        </p>
      ) : (
        <div className="card-soft p-3">
          <table className="table align-middle mb-0">
            <thead>
              <tr>
                <th>Job</th>
                <th>Company</th>
                <th>Applied On</th>
                <th>Eligibility</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody>
              {applications.map((a) => (
                <tr key={a._id}>
                  <td>
                    <Link to={`/student/jobs/${a.job_id}`}>{a.job_title}</Link>
                  </td>
                  <td>{a.company_name}</td>
                  <td className="small text-muted">
                    {new Date(a.application_date).toLocaleDateString()}
                  </td>
                  <td className="small">{a.eligibility_status}</td>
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
