import { useEffect, useState } from "react";
import api from "../../services/api";
import StatusBadge from "../../components/StatusBadge";
import Loading from "../../components/Loading";
import AlertMessage from "../../components/AlertMessage";

export default function Companies() {
  const [companies, setCompanies] = useState([]);
  const [loading, setLoading] = useState(true);
  const [message, setMessage] = useState("");

  const load = () => {
    api.get("/admin/companies").then((res) => {
      setCompanies(res.data.data || []);
      setLoading(false);
    });
  };

  useEffect(() => { load(); }, []);

  const approve = async (id) => {
    await api.put(`/admin/companies/${id}/approve`);
    setMessage("Company approved.");
    load();
  };

  const reject = async (id) => {
    await api.put(`/admin/companies/${id}/reject`);
    setMessage("Company rejected.");
    load();
  };

  if (loading) return <Loading />;

  return (
    <div>
      <h4 className="fw-bold mb-4">Manage Companies</h4>
      <AlertMessage type="success" message={message} onClose={() => setMessage("")} />

      <div className="card-soft p-3">
        <table className="table align-middle mb-0">
          <thead>
            <tr><th>Company</th><th>Industry</th><th>Location</th><th>Status</th><th>Actions</th></tr>
          </thead>
          <tbody>
            {companies.map((c) => (
              <tr key={c._id}>
                <td>{c.company_name}</td>
                <td>{c.industry}</td>
                <td>{c.location}</td>
                <td><StatusBadge status={c.status} /></td>
                <td>
                  {c.status === "pending" && (
                    <div className="d-flex gap-2">
                      <button className="btn btn-sm btn-outline-success" onClick={() => approve(c._id)}>Approve</button>
                      <button className="btn btn-sm btn-outline-danger" onClick={() => reject(c._id)}>Reject</button>
                    </div>
                  )}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
