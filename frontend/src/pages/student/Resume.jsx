import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { FiUpload, FiEdit2 } from "react-icons/fi";
import api from "../../services/api";
import Loading from "../../components/Loading";
import AlertMessage from "../../components/AlertMessage";

export default function Resume() {
  const [loading, setLoading] = useState(true);
  const [resume, setResume] = useState(null);
  const [file, setFile] = useState(null);
  const [uploading, setUploading] = useState(false);
  const [editing, setEditing] = useState(false);
  const [error, setError] = useState("");
  const [message, setMessage] = useState("");
  const [studentId, setStudentId] = useState(null);

  useEffect(() => {
    const load = async () => {
      const profileRes = await api.get("/students/me");
      setStudentId(profileRes.data.data._id);
      try {
        const res = await api.get(`/resume/student/${profileRes.data.data._id}`);
        setResume(res.data.data);
      } catch {
        setResume(null);
      } finally {
        setLoading(false);
      }
    };
    load();
  }, []);

  const handleUpload = async (e) => {
    e.preventDefault();
    if (!file) return;
    setUploading(true);
    setError("");
    setMessage("");
    try {
      const formData = new FormData();
      formData.append("resume", file);
      const res = await api.post("/resume/upload", formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });
      setResume(res.data.data);
      setMessage("Resume uploaded and parsed successfully!");
    } catch (err) {
      setError(err.message || "Failed to upload resume.");
    } finally {
      setUploading(false);
    }
  };

  const handleFieldChange = (field) => (e) => setResume({ ...resume, [field]: e.target.value });

  const handleSaveEdit = async () => {
    try {
      const res = await api.put(`/resume/${resume._id}`, {
        name: resume.name, email: resume.email, phone: resume.phone,
        skills: resume.skills, education: resume.education,
        projects: resume.projects, certifications: resume.certifications,
        experience: resume.experience,
      });
      setResume(res.data.data);
      setEditing(false);
      setMessage("Resume information updated.");
    } catch (err) {
      setError(err.message || "Failed to save changes.");
    }
  };

  if (loading) return <Loading />;

  return (
    <div>
      <h4 className="fw-bold mb-4">Resume</h4>
      <AlertMessage type="success" message={message} onClose={() => setMessage("")} />
      <AlertMessage type="danger" message={error} onClose={() => setError("")} />

      <div className="card-soft p-4 mb-4">
        <h6 className="fw-bold mb-3">Upload Resume (PDF only, max 5MB)</h6>
        <form onSubmit={handleUpload} className="d-flex gap-2">
          <input
            type="file"
            accept=".pdf"
            className="form-control"
            onChange={(e) => setFile(e.target.files[0])}
          />
          <button className="btn btn-primary d-flex align-items-center gap-2" type="submit" disabled={uploading || !file}>
            <FiUpload /> {uploading ? "Uploading..." : "Upload"}
          </button>
        </form>
      </div>

      {resume && (
        <div className="card-soft p-4">
          <div className="d-flex justify-content-between align-items-center mb-3">
            <h6 className="fw-bold mb-0">Parsed Resume Information</h6>
            {!editing ? (
              <button className="btn btn-sm btn-outline-primary d-flex align-items-center gap-1" onClick={() => setEditing(true)}>
                <FiEdit2 /> Edit
              </button>
            ) : (
              <div className="d-flex gap-2">
                <button className="btn btn-sm btn-primary" onClick={handleSaveEdit}>Save</button>
                <button className="btn btn-sm btn-outline-secondary" onClick={() => setEditing(false)}>Cancel</button>
              </div>
            )}
          </div>

          <div className="row g-3">
            <div className="col-md-4">
              <label className="form-label small text-muted">Name</label>
              <input className="form-control" disabled={!editing} value={resume.name || ""} onChange={handleFieldChange("name")} />
            </div>
            <div className="col-md-4">
              <label className="form-label small text-muted">Email</label>
              <input className="form-control" disabled={!editing} value={resume.email || ""} onChange={handleFieldChange("email")} />
            </div>
            <div className="col-md-4">
              <label className="form-label small text-muted">Phone</label>
              <input className="form-control" disabled={!editing} value={resume.phone || ""} onChange={handleFieldChange("phone")} />
            </div>
            <div className="col-12">
              <label className="form-label small text-muted">Skills (comma separated)</label>
              <input
                className="form-control"
                disabled={!editing}
                value={(resume.skills || []).join(", ")}
                onChange={(e) => setResume({ ...resume, skills: e.target.value.split(",").map((s) => s.trim()) })}
              />
            </div>
            <div className="col-12">
              <label className="form-label small text-muted">Education</label>
              <textarea className="form-control" rows="2" disabled={!editing} value={resume.education || ""} onChange={handleFieldChange("education")} />
            </div>
            <div className="col-12">
              <label className="form-label small text-muted">Projects</label>
              <textarea className="form-control" rows="2" disabled={!editing} value={resume.projects || ""} onChange={handleFieldChange("projects")} />
            </div>
            <div className="col-12">
              <label className="form-label small text-muted">Certifications</label>
              <textarea className="form-control" rows="2" disabled={!editing} value={resume.certifications || ""} onChange={handleFieldChange("certifications")} />
            </div>
            <div className="col-12">
              <label className="form-label small text-muted">Experience</label>
              <textarea className="form-control" rows="2" disabled={!editing} value={resume.experience || ""} onChange={handleFieldChange("experience")} />
            </div>
          </div>

          <div className="mt-3">
            <Link to="/student/resume-analysis" className="btn btn-outline-primary btn-sm">
              View AI Resume Analysis →
            </Link>
          </div>
        </div>
      )}
    </div>
  );
}
