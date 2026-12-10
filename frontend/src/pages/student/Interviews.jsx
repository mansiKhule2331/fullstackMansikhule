import { useEffect, useState } from "react";
import api from "../../services/api";
import StatusBadge from "../../components/StatusBadge";
import Loading from "../../components/Loading";

export default function Interviews() {
  const [interviews, setInterviews] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const load = async () => {
      const profileRes = await api.get("/students/me");
      const res = await api.get(`/interviews/student/${profileRes.data.data._id}`);
      setInterviews(res.data.data || []);
      setLoading(false);
    };
    load();
  }, []);

  if (loading) return <Loading />;

  return (
    <div>
      <h4 className="fw-bold mb-4">My Interviews</h4>

      {interviews.length === 0 ? (
        <p className="text-muted">No interviews scheduled yet.</p>
      ) : (
        <div className="row g-3">
          {interviews.map((iv) => (
            <div className="col-md-6" key={iv._id}>
              <div className="card-soft p-3">
                <div className="d-flex justify-content-between align-items-start mb-2">
                  <h6 className="fw-bold mb-0">{iv.job_title}</h6>
                  <StatusBadge status={iv.status} />
                </div>
                <div className="text-muted small mb-1">Round: {iv.round}</div>
                <div className="text-muted small mb-1">Date: {iv.date} at {iv.time}</div>
                <div className="text-muted small mb-1">Mode: {iv.mode}</div>
                {iv.location_or_link && (
                  <div className="text-muted small mb-1">Location/Link: {iv.location_or_link}</div>
                )}
                {iv.result && (
                  <div className="alert alert-info small mt-2 mb-0">
                    <strong>Result:</strong> {iv.result}
                    {iv.feedback && <div className="mt-1">{iv.feedback}</div>}
                  </div>
                )}
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
