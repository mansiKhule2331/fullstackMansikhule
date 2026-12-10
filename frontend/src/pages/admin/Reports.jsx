import { useState } from "react";
import api from "../../services/api";
import Loading from "../../components/Loading";

const REPORT_TYPES = ["students", "companies", "jobs", "applications", "interviews", "placements"];

export default function Reports() {
  const [reportType, setReportType] = useState("students");
  const [filters, setFilters] = useState({ department: "", academic_year: "", status: "" });
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(false);

  const generate = async () => {
    setLoading(true);
    const params = new URLSearchParams();
    if (filters.department) params.append("department", filters.department);
    if (filters.academic_year) params.append("academic_year", filters.academic_year);
    if (filters.status) params.append("status", filters.status);
    const res = await api.get(`/admin/reports/${reportType}?${params.toString()}`);
    setData(res.data.data || []);
    setLoading(false);
  };

  const columns = data && data.length > 0 ? Object.keys(data[0]).filter((k) => !["_id", "password"].includes(k)).slice(0, 6) : [];

  return (
    <div>
      <h4 className="fw-bold mb-4">Reports</h4>

      <div className="card-soft p-4 mb-4">
        <div className="row g-2">
          <div className="col-md-3">
            <label className="form-label small">Report Type</label>
            <select className="form-select" value={reportType} onChange={(e) => setReportType(e.target.value)}>
              {REPORT_TYPES.map((t) => <option key={t} value={t}>{t.charAt(0).toUpperCase() + t.slice(1)}</option>)}
            </select>
          </div>
          <div className="col-md-3">
            <label className="form-label small">Department</label>
            <input className="form-control" value={filters.department} onChange={(e) => setFilters({ ...filters, department: e.target.value })} />
          </div>
          <div className="col-md-3">
            <label className="form-label small">Academic Year / Placement Year</label>
            <input className="form-control" value={filters.academic_year} onChange={(e) => setFilters({ ...filters, academic_year: e.target.value })} />
          </div>
          <div className="col-md-3">
            <label className="form-label small">Application Status</label>
            <input className="form-control" value={filters.status} onChange={(e) => setFilters({ ...filters, status: e.target.value })} />
          </div>
        </div>
        <button className="btn btn-primary mt-3" onClick={generate} disabled={loading}>
          {loading ? "Generating..." : "Generate Report"}
        </button>
      </div>

      {loading && <Loading />}

      {data && !loading && (
        <div className="card-soft p-3">
          {data.length === 0 ? (
            <p className="text-muted small mb-0">No records found for this filter.</p>
          ) : (
            <div className="table-responsive">
              <table className="table align-middle mb-0">
                <thead>
                  <tr>{columns.map((c) => <th key={c}>{c.replace(/_/g, " ")}</th>)}</tr>
                </thead>
                <tbody>
                  {data.map((row, idx) => (
                    <tr key={idx}>
                      {columns.map((c) => (
                        <td key={c} className="small">
                          {Array.isArray(row[c]) ? row[c].join(", ") : String(row[c] ?? "—")}
                        </td>
                      ))}
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
