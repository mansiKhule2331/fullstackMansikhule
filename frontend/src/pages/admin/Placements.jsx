import { useEffect, useState } from "react";
import api from "../../services/api";
import Loading from "../../components/Loading";

export default function Placements() {
  const [placements, setPlacements] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api.get("/placements").then((res) => {
      setPlacements(res.data.data || []);
      setLoading(false);
    });
  }, []);

  if (loading) return <Loading />;

  return (
    <div>
      <h4 className="fw-bold mb-4">All Placements</h4>
      {placements.length === 0 ? (
        <p className="text-muted">No placements recorded yet.</p>
      ) : (
        <div className="card-soft p-3">
          <table className="table align-middle mb-0">
            <thead><tr><th>Student</th><th>Company</th><th>Job</th><th>Package</th><th>Joining Date</th><th>Year</th><th>Status</th></tr></thead>
            <tbody>
              {placements.map((p) => (
                <tr key={p._id}>
                  <td>{p.student_name}</td>
                  <td>{p.company_name}</td>
                  <td>{p.job_title}</td>
                  <td>{p.package}</td>
                  <td>{p.joining_date || "—"}</td>
                  <td>{p.placement_year}</td>
                  <td>{p.status}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
