import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { FiBriefcase, FiClipboard, FiCheckCircle, FiCalendar, FiAward } from "react-icons/fi";
import api from "../../services/api";
import StatCard from "../../components/StatCard";
import StatusBadge from "../../components/StatusBadge";
import Loading from "../../components/Loading";

export default function Dashboard() {
  const [loading, setLoading] = useState(true);
  const [company, setCompany] = useState(null);
  const [jobs, setJobs] = useState([]);
  const [applications, setApplications] = useState([]);

  useEffect(() => {
    const load = async () => {
      const companyRes = await api.get("/companies/me").catch(() => ({ data: { data: null } }));
      setCompany(companyRes.data.data);

      const myJobsRes = await api.get("/jobs/mine").catch(() => ({ data: { data: [] } }));
      const myJobs = myJobsRes.data.data || [];
      setJobs(myJobs);

      let allApps = [];
      for (const job of myJobs) {
        const appsRes = await api.get(`/applications/job/${job._id}`).catch(() => ({ data: { data: [] } }));
        allApps = allApps.concat((appsRes.data.data || []).map((a) => ({ ...a, job_title: job.title })));
      }
      setApplications(allApps);
      setLoading(false);
    };
    load();
  }, []);

  if (loading) return <Loading />;

  const activeJobs = jobs.filter((j) => j.status === "open" || j.status === "active").length;
  const shortlisted = applications.filter((a) => a.status === "Shortlisted").length;
  const selected = applications.filter((a) => a.status === "Selected").length;

  return (
    <div>
      <h4 className="fw-bold mb-1">Recruiter Dashboard</h4>
      <p className="text-muted mb-4">{company?.company_name || "Your company"}</p>

      <div className="row g-3 mb-4">
        <div className="col-6 col-md-3">
          <StatCard title="Active Jobs" value={activeJobs} icon={<FiBriefcase />} color="#4f46e5" />
        </div>
        <div className="col-6 col-md-3">
          <StatCard title="Applications" value={applications.length} icon={<FiClipboard />} color="#0ea5e9" />
        </div>
        <div className="col-6 col-md-3">
          <StatCard title="Shortlisted" value={shortlisted} icon={<FiCheckCircle />} color="#d97706" />
        </div>
        <div className="col-6 col-md-3">
          <StatCard title="Selected" value={selected} icon={<FiAward />} color="#16a34a" />
        </div>
      </div>

      <div className="row g-3">
        <div className="col-md-7">
          <div className="card-soft p-3">
            <div className="d-flex justify-content-between align-items-center mb-3">
              <h6 className="fw-bold mb-0">Recent Applications</h6>
              <Link to="/recruiter/applications" className="small">View all</Link>
            </div>
            {applications.length === 0 ? (
              <p className="text-muted small mb-0">No applications yet.</p>
            ) : (
              <table className="table table-sm align-middle">
                <thead><tr><th>Candidate</th><th>Job</th><th>Status</th></tr></thead>
                <tbody>
                  {applications.slice(0, 6).map((a) => (
                    <tr key={a._id}>
                      <td>{a.student_name}</td>
                      <td>{a.job_title}</td>
                      <td><StatusBadge status={a.status} /></td>
                    </tr>
                  ))}
                </tbody>
              </table>
            )}
          </div>
        </div>

        <div className="col-md-5">
          <div className="card-soft p-3">
            <div className="d-flex justify-content-between align-items-center mb-3">
              <h6 className="fw-bold mb-0">Active Jobs</h6>
              <Link to="/recruiter/jobs" className="small">Manage</Link>
            </div>
            {jobs.length === 0 ? (
              <p className="text-muted small mb-0">
                No jobs posted yet. <Link to="/recruiter/jobs">Create your first job</Link>.
              </p>
            ) : (
              jobs.slice(0, 6).map((j) => (
                <div key={j._id} className="d-flex justify-content-between border-bottom py-2 small">
                  <span>{j.title}</span>
                  <StatusBadge status={j.status} />
                </div>
              ))
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
