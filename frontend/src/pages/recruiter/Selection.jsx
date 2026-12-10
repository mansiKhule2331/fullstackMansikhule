import { useEffect, useState } from "react";
import api from "../../services/api";
import Loading from "../../components/Loading";
import AlertMessage from "../../components/AlertMessage";
import Modal from "../../components/Modal";

export default function Selection() {
  const [jobs, setJobs] = useState([]);
  const [applications, setApplications] = useState([]);
  const [loading, setLoading] = useState(true);
  const [showModal, setShowModal] = useState(false);
  const [activeApp, setActiveApp] = useState(null);
  const [packageForm, setPackageForm] = useState({ package: "", joining_date: "", placement_year: "" });
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  const loadData = async () => {
    setLoading(true);
    const jobsRes = await api.get("/jobs/mine");
    const myJobs = jobsRes.data.data || [];
    setJobs(myJobs);
    let allApps = [];
    for (const job of myJobs) {
      const appsRes = await api.get(`/applications/job/${job._id}`).catch(() => ({ data: { data: [] } }));
      allApps = allApps.concat((appsRes.data.data || []).map((a) => ({ ...a, job_title: job.title, job_id: job._id })));
    }
    setApplications(allApps.filter((a) => ["Interview Scheduled", "Shortlisted", "Selected"].includes(a.status)));
    setLoading(false);
  };

  useEffect(() => { loadData(); }, []);

  const reject = async (appId) => {
    try {
      await api.put(`/applications/${appId}/status`, { status: "Not Selected" });
      setMessage("Candidate marked as not selected.");
      loadData();
    } catch (err) {
      setError(err.message || "Failed to update.");
    }
  };

  const openSelectModal = (app) => {
    setActiveApp(app);
    setPackageForm({ package: "", joining_date: "", placement_year: new Date().getFullYear().toString() });
    setShowModal(true);
  };

  const confirmSelection = async (e) => {
    e.preventDefault();
    try {
      await api.post("/placements", {
        student_id: activeApp.student_id, job_id: activeApp.job_id, ...packageForm,
      });
      setMessage("Candidate selected and placement recorded!");
      setShowModal(false);
      loadData();
    } catch (err) {
      setError(err.message || "Failed to record placement.");
    }
  };

  if (loading) return <Loading />;

  return (
    <div>
      <h4 className="fw-bold mb-4">Final Selection</h4>
      <AlertMessage type="success" message={message} onClose={() => setMessage("")} />
      <AlertMessage type="danger" message={error} onClose={() => setError("")} />

      {applications.length === 0 ? (
        <p className="text-muted">No candidates awaiting a final decision.</p>
      ) : (
        <div className="card-soft p-3">
          <table className="table align-middle mb-0">
            <thead><tr><th>Candidate</th><th>Job</th><th>Status</th><th>Actions</th></tr></thead>
            <tbody>
              {applications.map((a) => (
                <tr key={a._id}>
                  <td>{a.student_name}</td>
                  <td>{a.job_title}</td>
                  <td>{a.status}</td>
                  <td>
                    {a.status !== "Selected" ? (
                      <div className="d-flex gap-2">
                        <button className="btn btn-sm btn-success" onClick={() => openSelectModal(a)}>Select</button>
                        <button className="btn btn-sm btn-outline-danger" onClick={() => reject(a._id)}>Reject</button>
                      </div>
                    ) : (
                      <span className="text-success small fw-semibold">Placed ✓</span>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      <Modal
        show={showModal}
        title="Confirm Selection & Placement"
        onClose={() => setShowModal(false)}
        footer={
          <>
            <button className="btn btn-outline-secondary" onClick={() => setShowModal(false)}>Cancel</button>
            <button className="btn btn-primary" onClick={confirmSelection}>Confirm</button>
          </>
        }
      >
        <div className="mb-3">
          <label className="form-label">Package</label>
          <input className="form-control" placeholder="e.g. 8.5 LPA" value={packageForm.package} onChange={(e) => setPackageForm({ ...packageForm, package: e.target.value })} required />
        </div>
        <div className="mb-3">
          <label className="form-label">Joining Date</label>
          <input type="date" className="form-control" value={packageForm.joining_date} onChange={(e) => setPackageForm({ ...packageForm, joining_date: e.target.value })} />
        </div>
        <div className="mb-3">
          <label className="form-label">Placement Year</label>
          <input className="form-control" value={packageForm.placement_year} onChange={(e) => setPackageForm({ ...packageForm, placement_year: e.target.value })} />
        </div>
      </Modal>
    </div>
  );
}
