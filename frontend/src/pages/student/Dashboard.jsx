import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { FiClipboard, FiTarget, FiCalendar, FiAward, FiFileText, FiCheckCircle } from "react-icons/fi";
import api from "../../services/api";
import { useAuth } from "../../context/AuthContext";
import StatCard from "../../components/StatCard";
import JobCard from "../../components/JobCard";
import StatusBadge from "../../components/StatusBadge";
import Loading from "../../components/Loading";

export default function Dashboard() {
  const { user } = useAuth();
  const [loading, setLoading] = useState(true);
  const [studentId, setStudentId] = useState(null);
  const [applications, setApplications] = useState([]);
  const [interviews, setInterviews] = useState([]);
  const [recommendations, setRecommendations] = useState([]);
  const [resumeScore, setResumeScore] = useState(null);
  const [notifications, setNotifications] = useState([]);

  useEffect(() => {
    const load = async () => {
      try {
        const profileRes = await api.get("/students/me");
        const student = profileRes.data.data;
        const sid = student._id;
        setStudentId(sid);

        const [appsRes, interviewsRes, recRes, notifRes] = await Promise.all([
          api.get(`/applications/student/${sid}`).catch(() => ({ data: { data: [] } })),
          api.get(`/interviews/student/${sid}`).catch(() => ({ data: { data: [] } })),
          api.get(`/ai/job-recommendations/${sid}`).catch(() => ({ data: { data: [] } })),
          api.get(`/notifications/${student.user_id}`).catch(() => ({ data: { data: [] } })),
        ]);
        setApplications(appsRes.data.data || []);
        setInterviews(interviewsRes.data.data || []);
        setRecommendations((recRes.data.data || []).slice(0, 3));
        setNotifications((notifRes.data.data || []).slice(0, 5));

        const resumeRes = await api.get(`/resume/student/${sid}`).catch(() => null);
        if (resumeRes) {
          const analyzeRes = await api.post("/resume/analyze", {}).catch(() => null);
          if (analyzeRes) setResumeScore(analyzeRes.data.data.overall_score);
        }
      } finally {
        setLoading(false);
      }
    };
    load();
  }, []);

  if (loading) return <Loading />;

  const shortlisted = applications.filter((a) => a.status === "Shortlisted").length;
  const eligible = recommendations.filter((r) => r.eligible).length;

  return (
    <div>
      <h4 className="fw-bold mb-1">Welcome back, {user?.name?.split(" ")[0]} 👋</h4>
      <p className="text-muted mb-4">Here's a quick overview of your placement journey.</p>

      <div className="row g-3 mb-4">
        <div className="col-6 col-md-3">
          <StatCard title="Applications" value={applications.length} icon={<FiClipboard />} color="#4f46e5" />
        </div>
        <div className="col-6 col-md-3">
          <StatCard title="Eligible Jobs" value={eligible} icon={<FiCheckCircle />} color="#0ea5e9" />
        </div>
        <div className="col-6 col-md-3">
          <StatCard title="Interviews" value={interviews.length} icon={<FiCalendar />} color="#d97706" />
        </div>
        <div className="col-6 col-md-3">
          <StatCard title="Shortlisted" value={shortlisted} icon={<FiAward />} color="#16a34a" />
        </div>
      </div>

      <div className="row g-3">
        <div className="col-md-8">
          <div className="card-soft p-3 mb-3">
            <div className="d-flex justify-content-between align-items-center mb-3">
              <h6 className="fw-bold mb-0">Recommended Jobs</h6>
              <Link to="/student/recommendations" className="small">View all</Link>
            </div>
            {recommendations.length === 0 ? (
              <p className="text-muted small mb-0">
                Upload your resume to get AI-powered job recommendations.
              </p>
            ) : (
              <div className="row g-3">
                {recommendations.map((rec) => (
                  <div className="col-md-4" key={rec.job_id}>
                    <JobCard job={rec} matchScore={rec.match_score} />
                  </div>
                ))}
              </div>
            )}
          </div>

          <div className="card-soft p-3">
            <div className="d-flex justify-content-between align-items-center mb-3">
              <h6 className="fw-bold mb-0">Recent Applications</h6>
              <Link to="/student/applications" className="small">View all</Link>
            </div>
            {applications.length === 0 ? (
              <p className="text-muted small mb-0">You haven't applied to any jobs yet.</p>
            ) : (
              <table className="table table-sm align-middle">
                <thead>
                  <tr><th>Job</th><th>Company</th><th>Status</th></tr>
                </thead>
                <tbody>
                  {applications.slice(0, 5).map((a) => (
                    <tr key={a._id}>
                      <td>{a.job_title}</td>
                      <td>{a.company_name}</td>
                      <td><StatusBadge status={a.status} /></td>
                    </tr>
                  ))}
                </tbody>
              </table>
            )}
          </div>
        </div>

        <div className="col-md-4">
          <div className="card-soft p-3 mb-3">
            <h6 className="fw-bold mb-3 d-flex align-items-center gap-2"><FiFileText /> Resume Score</h6>
            {resumeScore !== null ? (
              <>
                <div className="progress progress-thin mb-2">
                  <div className="progress-bar bg-success" style={{ width: `${resumeScore}%` }}></div>
                </div>
                <div className="text-muted small">{resumeScore}% overall match</div>
              </>
            ) : (
              <p className="text-muted small mb-0">
                <Link to="/student/resume">Upload a resume</Link> to see your AI score.
              </p>
            )}
          </div>

          <div className="card-soft p-3 mb-3">
            <h6 className="fw-bold mb-3">Upcoming Interviews</h6>
            {interviews.filter((i) => i.status === "Scheduled").length === 0 ? (
              <p className="text-muted small mb-0">No upcoming interviews.</p>
            ) : (
              interviews
                .filter((i) => i.status === "Scheduled")
                .slice(0, 3)
                .map((iv) => (
                  <div key={iv._id} className="d-flex justify-content-between border-bottom py-2 small">
                    <span>{iv.job_title}</span>
                    <span className="text-muted">{iv.date}</span>
                  </div>
                ))
            )}
          </div>

          <div className="card-soft p-3">
            <h6 className="fw-bold mb-3">Notifications</h6>
            {notifications.length === 0 ? (
              <p className="text-muted small mb-0">No new notifications.</p>
            ) : (
              notifications.map((n) => (
                <div key={n._id} className="border-bottom py-2">
                  <div className="small fw-semibold">{n.title}</div>
                  <div className="text-muted" style={{ fontSize: "0.78rem" }}>{n.message}</div>
                </div>
              ))
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
