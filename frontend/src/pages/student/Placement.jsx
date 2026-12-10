import { useEffect, useState } from "react";
import { FiAward } from "react-icons/fi";
import api from "../../services/api";
import Loading from "../../components/Loading";

export default function Placement() {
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
      <h4 className="fw-bold mb-4">Placement Status</h4>

      {placements.length === 0 ? (
        <div className="card-soft p-4 text-center">
          <FiAward size={40} className="text-muted mb-3" />
          <p className="text-muted mb-0">You have not been placed yet. Keep applying and stay eligible!</p>
        </div>
      ) : (
        placements.map((p) => (
          <div key={p._id} className="card-soft p-4 mb-3">
            <div className="d-flex align-items-center gap-3 mb-3">
              <FiAward size={32} className="text-success" />
              <div>
                <h5 className="fw-bold mb-0">Congratulations! 🎉</h5>
                <div className="text-muted small">You have been placed.</div>
              </div>
            </div>
            <div className="row">
              <div className="col-md-4">
                <div className="text-muted small">Company</div>
                <div className="fw-semibold">{p.company_name}</div>
              </div>
              <div className="col-md-4">
                <div className="text-muted small">Job Title</div>
                <div className="fw-semibold">{p.job_title}</div>
              </div>
              <div className="col-md-4">
                <div className="text-muted small">Package</div>
                <div className="fw-semibold">{p.package}</div>
              </div>
              <div className="col-md-4 mt-3">
                <div className="text-muted small">Joining Date</div>
                <div className="fw-semibold">{p.joining_date || "TBD"}</div>
              </div>
              <div className="col-md-4 mt-3">
                <div className="text-muted small">Status</div>
                <div className="fw-semibold">{p.status}</div>
              </div>
            </div>
          </div>
        ))
      )}
    </div>
  );
}
