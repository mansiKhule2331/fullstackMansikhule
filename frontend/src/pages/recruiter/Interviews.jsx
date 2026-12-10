import { useEffect, useState } from "react";
import api from "../../services/api";
import StatusBadge from "../../components/StatusBadge";
import Loading from "../../components/Loading";
import AlertMessage from "../../components/AlertMessage";
import Modal from "../../components/Modal";

export default function Interviews() {
  const [jobs, setJobs] = useState([]);
  const [applications, setApplications] = useState([]);
  const [interviews, setInterviews] = useState([]);
  const [loading, setLoading] = useState(true);
  const [showModal, setShowModal] = useState(false);
  const [form, setForm] = useState({ application_id: "", student_id: "", job_id: "", date: "", time: "", mode: "Online", location_or_link: "" });
  const [error, setError] = useState("");
  const [message, setMessage] = useState("");

  const loadData = async () => {
    setLoading(true);
    const jobsRes = await api.get("/jobs/mine");
    const myJobs = jobsRes.data.data || [];
    setJobs(myJobs);

    let allApps = [];
    let allInterviews = [];
    for (const job of myJobs) {
      const appsRes = await api.get(`/applications/job/${job._id}`).catch(() => ({ data: { data: [] } }));
      allApps = allApps.concat((appsRes.data.data || []).map((a) => ({ ...a, job_title: job.title })));
      const ivRes = await api.get(`/interviews/job/${job._id}`).catch(() => ({ data: { data: [] } }));
      allInterviews = allInterviews.concat(ivRes.data.data || []);
    }
    setApplications(allApps.filter((a) => ["Shortlisted", "Interview Scheduled"].includes(a.status)));
    setInterviews(allInterviews);
    setLoading(false);
  };

  useEffect(() => { loadData(); }, []);

  const openSchedule = (app) => {
    setForm({
      application_id: app._id, student_id: app.student_id, job_id: app.job_id,
      date: "", time: "", mode: "Online", location_or_link: "",
    });
    setShowModal(true);
  };

  const handleSchedule = async (e) => {
    e.preventDefault();
    try {
      await api.post("/interviews", form);
      setMessage("Interview scheduled.");
      setShowModal(false);
      loadData();
    } catch (err) {
      setError(err.message || "Failed to schedule interview.");
    }
  };

  const updateResult = async (interviewId, status, result) => {
    try {
      await api.put(`/interviews/${interviewId}`, { status, result });
      setMessage("Interview updated.");
      loadData();
    } catch (err) {
      setError(err.message || "Failed to update interview.");
    }
  };

  if (loading) return <Loading />;

  return (
    <div>
      <h4 className="fw-bold mb-4">Interviews</h4>
      <AlertMessage type="success" message={message} onClose={() => setMessage("")} />
      <AlertMessage type="danger" message={error} onClose={() => setError("")} />

      <div className="card-soft p-3 mb-4">
        <h6 className="fw-bold mb-3">Shortlisted Candidates — Schedule Interview</h6>
        {applications.length === 0 ? (
          <p className="text-muted small mb-0">No shortlisted candidates pending interview scheduling.</p>
        ) : (
          applications.map((a) => (
            <div key={a._id} className="d-flex justify-content-between align-items-center border-bottom py-2">
              <div>
                <div className="fw-semibold small">{a.student_name}</div>
                <div className="text-muted small">{a.job_title}</div>
              </div>
              <button className="btn btn-sm btn-outline-primary" onClick={() => openSchedule(a)}>Schedule</button>
            </div>
          ))
        )}
      </div>

      <div className="card-soft p-3">
        <h6 className="fw-bold mb-3">Scheduled Interviews</h6>
        {interviews.length === 0 ? (
          <p className="text-muted small mb-0">No interviews scheduled yet.</p>
        ) : (
          <table className="table align-middle mb-0">
            <thead><tr><th>Date</th><th>Mode</th><th>Status</th><th>Result</th><th>Actions</th></tr></thead>
            <tbody>
              {interviews.map((iv) => (
                <tr key={iv._id}>
                  <td className="small">{iv.date} {iv.time}</td>
                  <td className="small">{iv.mode}</td>
                  <td><StatusBadge status={iv.status} /></td>
                  <td className="small">{iv.result || "—"}</td>
                  <td>
                    {iv.status === "Scheduled" && (
                      <div className="d-flex gap-1">
                        <button className="btn btn-sm btn-outline-success" onClick={() => updateResult(iv._id, "Completed", "Passed")}>Mark Passed</button>
                        <button className="btn btn-sm btn-outline-danger" onClick={() => updateResult(iv._id, "Completed", "Failed")}>Mark Failed</button>
                      </div>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </div>

      <Modal
        show={showModal}
        title="Schedule Interview"
        onClose={() => setShowModal(false)}
        footer={
          <>
            <button className="btn btn-outline-secondary" onClick={() => setShowModal(false)}>Cancel</button>
            <button className="btn btn-primary" onClick={handleSchedule}>Schedule</button>
          </>
        }
      >
        <div className="mb-3">
          <label className="form-label">Date</label>
          <input type="date" className="form-control" value={form.date} onChange={(e) => setForm({ ...form, date: e.target.value })} required />
        </div>
        <div className="mb-3">
          <label className="form-label">Time</label>
          <input type="time" className="form-control" value={form.time} onChange={(e) => setForm({ ...form, time: e.target.value })} required />
        </div>
        <div className="mb-3">
          <label className="form-label">Mode</label>
          <select className="form-select" value={form.mode} onChange={(e) => setForm({ ...form, mode: e.target.value })}>
            <option>Online</option>
            <option>Offline</option>
            <option>AI Interview</option>
          </select>
        </div>
        <div className="mb-3">
          <label className="form-label">Location / Meeting Link</label>
          <input className="form-control" value={form.location_or_link} onChange={(e) => setForm({ ...form, location_or_link: e.target.value })} />
        </div>
      </Modal>
    </div>
  );
}
