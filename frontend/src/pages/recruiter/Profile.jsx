import { useEffect, useState } from "react";
import api from "../../services/api";
import Loading from "../../components/Loading";
import AlertMessage from "../../components/AlertMessage";
import StatusBadge from "../../components/StatusBadge";

export default function Profile() {
  const [company, setCompany] = useState(null);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  useEffect(() => {
    api.get("/companies/me").then((res) => {
      setCompany(res.data.data);
      setLoading(false);
    });
  }, []);

  const update = (field) => (e) => setCompany({ ...company, [field]: e.target.value });

  const handleSave = async (e) => {
    e.preventDefault();
    setSaving(true);
    setError("");
    setMessage("");
    try {
      const res = await api.put(`/companies/${company._id}`, {
        company_name: company.company_name, phone: company.phone, industry: company.industry,
        location: company.location, website: company.website, description: company.description,
      });
      setCompany(res.data.data);
      setMessage("Company profile updated.");
    } catch (err) {
      setError(err.message || "Failed to update profile.");
    } finally {
      setSaving(false);
    }
  };

  if (loading) return <Loading />;

  return (
    <div>
      <h4 className="fw-bold mb-4">Company Profile</h4>
      <AlertMessage type="success" message={message} onClose={() => setMessage("")} />
      <AlertMessage type="danger" message={error} onClose={() => setError("")} />

      {company.status !== "approved" && (
        <div className="alert alert-warning">
          Your company status is <StatusBadge status={company.status} />. You must be approved by
          the placement office before you can post jobs.
        </div>
      )}

      <div className="card-soft p-4">
        <form onSubmit={handleSave}>
          <div className="row g-3">
            <div className="col-md-6">
              <label className="form-label">Company Name</label>
              <input className="form-control" value={company.company_name || ""} onChange={update("company_name")} />
            </div>
            <div className="col-md-6">
              <label className="form-label">Email</label>
              <input className="form-control" value={company.email || ""} disabled />
            </div>
            <div className="col-md-6">
              <label className="form-label">Industry</label>
              <input className="form-control" value={company.industry || ""} onChange={update("industry")} />
            </div>
            <div className="col-md-6">
              <label className="form-label">Location</label>
              <input className="form-control" value={company.location || ""} onChange={update("location")} />
            </div>
            <div className="col-md-6">
              <label className="form-label">Website</label>
              <input className="form-control" value={company.website || ""} onChange={update("website")} />
            </div>
            <div className="col-md-6">
              <label className="form-label">Phone</label>
              <input className="form-control" value={company.phone || ""} onChange={update("phone")} />
            </div>
            <div className="col-12">
              <label className="form-label">Description</label>
              <textarea className="form-control" rows="3" value={company.description || ""} onChange={update("description")} />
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
