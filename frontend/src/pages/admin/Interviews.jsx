import { useEffect, useState } from "react";
import api from "../../services/api";
import StatusBadge from "../../components/StatusBadge";
import Loading from "../../components/Loading";

export default function Interviews() {
  const [interviews, setInterviews] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api.get("/admin/interviews").then((res) => {
      setInterviews(res.data.data || []);
      setLoading(false);
    });
  }, []);

  if (loading) return <Loading />;

  return (
    <div>
      <h4 className="fw-bold mb-4">All Interviews</h4>
      {interviews.length === 0 ? (
        <p className="text-muted">No interviews scheduled yet.</p>
      ) : (
        <div className="card-soft p-3">
          <table className="table align-middle mb-0">
            <thead><tr><th>Date</th><th>Time</th><th>Mode</th><th>Round</th><th>Status</th><th>Result</th></tr></thead>
            <tbody>
              {interviews.map((iv) => (
                <tr key={iv._id}>
                  <td>{iv.date}</td>
                  <td>{iv.time}</td>
                  <td>{iv.mode}</td>
                  <td>{iv.round}</td>
                  <td><StatusBadge status={iv.status} /></td>
                  <td>{iv.result || "—"}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
