import { useEffect, useState } from "react";
import api from "../../services/api";
import StatusBadge from "../../components/StatusBadge";
import Loading from "../../components/Loading";
import AlertMessage from "../../components/AlertMessage";

export default function Students() {
  const [students, setStudents] = useState([]);
  const [loading, setLoading] = useState(true);
  const [message, setMessage] = useState("");

  const load = () => {
    api.get("/admin/students").then((res) => {
      setStudents(res.data.data || []);
      setLoading(false);
    });
  };

  useEffect(() => { load(); }, []);

  const verify = async (id) => {
    await api.put(`/admin/students/${id}/verify`);
    setMessage("Student verified.");
    load();
  };

  if (loading) return <Loading />;

  return (
    <div>
      <h4 className="fw-bold mb-4">Manage Students</h4>
      <AlertMessage type="success" message={message} onClose={() => setMessage("")} />

      <div className="card-soft p-3">
        <table className="table align-middle mb-0">
          <thead>
            <tr><th>Name</th><th>Email</th><th>Dept</th><th>CGPA</th><th>Status</th><th>Actions</th></tr>
          </thead>
          <tbody>
            {students.map((s) => (
              <tr key={s._id}>
                <td>{s.name}</td>
                <td>{s.email}</td>
                <td>{s.department}</td>
                <td>{s.cgpa}</td>
                <td><StatusBadge status={s.status} /></td>
                <td>
                  {s.status !== "active" && (
                    <button className="btn btn-sm btn-outline-success" onClick={() => verify(s._id)}>Verify</button>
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
