import { useState } from "react";
import { useNavigate } from "react-router-dom";
import api from "../../services/api";
import AlertMessage from "../../components/AlertMessage";

export default function CreateJob() {
  const navigate = useNavigate();
  const [form, setForm] = useState({
    title: "", description: "", required_skills: "", minimum_cgpa: "",
    minimum_tenth: "", minimum_twelfth: "", backlog_allowed: 0,
    qualification: "", experience_required: "", salary: "", location: "",
    job_type: "Full-time", deadline: "",
  });
  const [error, setError] = useState("");
  const [submitting, setSubmitting] = useState(false);

  const update = (field) => (e) => setForm({ ...form, [field]: e.target.value });

  const handleSubmit = async (e) => {
    e.preventDefault();
    setSubmitting(true);
    setError("");
    try {
      await api.post("/jobs", {
        ...form,
        required_skills: form.required_skills.split(",").map((s) => s.trim().toLowerCase()).filter(Boolean),
      });
      navigate("/recruiter/jobs");
    } catch (err) {
      setError(err.message || "Failed to create job.");
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div>
      <h4 className="fw-bold mb-4">Post a New Job</h4>
      <AlertMessage type="danger" message={error} onClose={() => setError("")} />

      <div className="card-soft p-4">
        <form onSubmit={handleSubmit}>
          <div className="row g-3">
            <div className="col-md-6">
              <label className="form-label">Job Title</label>
              <input className="form-control" value={form.title} onChange={update("title")} required />
            </div>
            <div className="col-md-6">
              <label className="form-label">Job Type</label>
              <select className="form-select" value={form.job_type} onChange={update("job_type")}>
                <option>Full-time</option>
                <option>Internship</option>
                <option>Part-time</option>
                <option>Contract</option>
              </select>
            </div>
            <div className="col-12">
              <label className="form-label">Description</label>
              <textarea className="form-control" rows="3" value={form.description} onChange={update("description")} required />
            </div>
            <div className="col-12">
              <label className="form-label">Required Skills (comma separated)</label>
              <input className="form-control" placeholder="python, flask, mongodb" value={form.required_skills} onChange={update("required_skills")} required />
            </div>
            <div className="col-md-4">
              <label className="form-label">Minimum CGPA</label>
              <input type="number" step="0.1" min="0" max="10" className="form-control" value={form.minimum_cgpa} onChange={update("minimum_cgpa")} />
            </div>
            <div className="col-md-4">
              <label className="form-label">Minimum 10th %</label>
              <input type="number" step="0.1" min="0" max="100" className="form-control" value={form.minimum_tenth} onChange={update("minimum_tenth")} />
            </div>
            <div className="col-md-4">
              <label className="form-label">Minimum 12th %</label>
              <input type="number" step="0.1" min="0" max="100" className="form-control" value={form.minimum_twelfth} onChange={update("minimum_twelfth")} />
            </div>
            <div className="col-md-4">
              <label className="form-label">Backlogs Allowed</label>
              <input type="number" min="0" className="form-control" value={form.backlog_allowed} onChange={update("backlog_allowed")} />
            </div>
            <div className="col-md-4">
              <label className="form-label">Qualification</label>
              <input className="form-control" value={form.qualification} onChange={update("qualification")} placeholder="e.g. MCA / B.Tech" />
            </div>
            <div className="col-md-4">
              <label className="form-label">Experience Required</label>
              <input className="form-control" value={form.experience_required} onChange={update("experience_required")} placeholder="e.g. 0-1 years" />
            </div>
            <div className="col-md-4">
              <label className="form-label">Salary</label>
              <input className="form-control" value={form.salary} onChange={update("salary")} placeholder="e.g. 6-8 LPA" />
            </div>
            <div className="col-md-4">
              <label className="form-label">Location</label>
              <input className="form-control" value={form.location} onChange={update("location")} required />
            </div>
            <div className="col-md-4">
              <label className="form-label">Application Deadline</label>
              <input type="date" className="form-control" value={form.deadline} onChange={update("deadline")} required />
            </div>
          </div>

          <div className="alert alert-info small mt-4">
            Your job posting will be submitted for placement office approval before it becomes visible to students.
          </div>

          <button className="btn btn-primary" type="submit" disabled={submitting}>
            {submitting ? "Submitting..." : "Submit Job for Approval"}
          </button>
        </form>
      </div>
    </div>
  );
}
