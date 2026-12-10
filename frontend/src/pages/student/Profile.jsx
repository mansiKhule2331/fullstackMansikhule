import { useEffect, useState } from "react";
import api from "../../services/api";
import Loading from "../../components/Loading";
import AlertMessage from "../../components/AlertMessage";

export default function Profile() {
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [profile, setProfile] = useState(null);
  const [skillInput, setSkillInput] = useState("");
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  useEffect(() => {
    api.get("/students/me").then((res) => {
      setProfile(res.data.data);
      setLoading(false);
    });
  }, []);

  const update = (field) => (e) => setProfile({ ...profile, [field]: e.target.value });

  const addSkill = () => {
    if (!skillInput.trim()) return;
    setProfile({ ...profile, skills: [...(profile.skills || []), skillInput.trim().toLowerCase()] });
    setSkillInput("");
  };

  const removeSkill = (skill) => {
    setProfile({ ...profile, skills: profile.skills.filter((s) => s !== skill) });
  };

  const handleSave = async (e) => {
    e.preventDefault();
    setSaving(true);
    setError("");
    setMessage("");
    try {
      const payload = {
        course: profile.course, department: profile.department, academic_year: profile.academic_year,
        cgpa: profile.cgpa, tenth_percentage: profile.tenth_percentage, twelfth_percentage: profile.twelfth_percentage,
        backlogs: profile.backlogs, skills: profile.skills, phone: profile.phone, address: profile.address,
        roll_no: profile.roll_no,
      };
      const res = await api.put(`/students/${profile._id}`, payload);
      setProfile(res.data.data);
      setMessage("Profile updated successfully.");
    } catch (err) {
      setError(err.message || "Failed to update profile.");
    } finally {
      setSaving(false);
    }
  };

  if (loading) return <Loading />;

  return (
    <div>
      <h4 className="fw-bold mb-4">My Profile</h4>
      <AlertMessage type="success" message={message} onClose={() => setMessage("")} />
      <AlertMessage type="danger" message={error} onClose={() => setError("")} />

      <div className="card-soft p-4">
        <div className="row mb-4">
          <div className="col-md-6">
            <div className="text-muted small">Name</div>
            <div className="fw-semibold">{profile.name}</div>
          </div>
          <div className="col-md-6">
            <div className="text-muted small">Email</div>
            <div className="fw-semibold">{profile.email}</div>
          </div>
        </div>

        <form onSubmit={handleSave}>
          <div className="row g-3">
            <div className="col-md-4">
              <label className="form-label">Roll Number</label>
              <input className="form-control" value={profile.roll_no || ""} onChange={update("roll_no")} />
            </div>
            <div className="col-md-4">
              <label className="form-label">Course</label>
              <input className="form-control" value={profile.course || ""} onChange={update("course")} />
            </div>
            <div className="col-md-4">
              <label className="form-label">Department</label>
              <input className="form-control" value={profile.department || ""} onChange={update("department")} />
            </div>
            <div className="col-md-4">
              <label className="form-label">Academic Year</label>
              <input className="form-control" value={profile.academic_year || ""} onChange={update("academic_year")} />
            </div>
            <div className="col-md-4">
              <label className="form-label">CGPA</label>
              <input type="number" step="0.01" min="0" max="10" className="form-control" value={profile.cgpa || ""} onChange={update("cgpa")} />
            </div>
            <div className="col-md-4">
              <label className="form-label">Backlogs</label>
              <input type="number" min="0" className="form-control" value={profile.backlogs || 0} onChange={update("backlogs")} />
            </div>
            <div className="col-md-6">
              <label className="form-label">10th Percentage</label>
              <input type="number" step="0.01" min="0" max="100" className="form-control" value={profile.tenth_percentage || ""} onChange={update("tenth_percentage")} />
            </div>
            <div className="col-md-6">
              <label className="form-label">12th Percentage</label>
              <input type="number" step="0.01" min="0" max="100" className="form-control" value={profile.twelfth_percentage || ""} onChange={update("twelfth_percentage")} />
            </div>
            <div className="col-md-6">
              <label className="form-label">Phone</label>
              <input className="form-control" value={profile.phone || ""} onChange={update("phone")} />
            </div>
            <div className="col-md-6">
              <label className="form-label">Address</label>
              <input className="form-control" value={profile.address || ""} onChange={update("address")} />
            </div>

            <div className="col-12">
              <label className="form-label">Skills</label>
              <div className="d-flex gap-2 mb-2">
                <input
                  className="form-control"
                  placeholder="e.g. python"
                  value={skillInput}
                  onChange={(e) => setSkillInput(e.target.value)}
                  onKeyDown={(e) => e.key === "Enter" && (e.preventDefault(), addSkill())}
                />
                <button type="button" className="btn btn-outline-primary" onClick={addSkill}>Add</button>
              </div>
              <div>
                {(profile.skills || []).map((skill) => (
                  <span key={skill} className="badge bg-light text-dark border me-1 mb-1">
                    {skill} <span role="button" onClick={() => removeSkill(skill)}>&times;</span>
                  </span>
                ))}
              </div>
            </div>
          </div>

          <button className="btn btn-primary mt-4" type="submit" disabled={saving}>
            {saving ? "Saving..." : "Save Changes"}
          </button>
        </form>
      </div>
    </div>
  );
}
