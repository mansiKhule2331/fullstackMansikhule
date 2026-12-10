import { useEffect, useState } from "react";
import { FiUsers, FiBriefcase, FiClipboard, FiCalendar, FiAward, FiTrendingUp } from "react-icons/fi";
import api from "../../services/api";
import StatCard from "../../components/StatCard";
import Loading from "../../components/Loading";
import { Bar, Doughnut } from "react-chartjs-2";
import {
  Chart as ChartJS, CategoryScale, LinearScale, BarElement, ArcElement, Tooltip, Legend,
} from "chart.js";

ChartJS.register(CategoryScale, LinearScale, BarElement, ArcElement, Tooltip, Legend);

export default function Dashboard() {
  const [summary, setSummary] = useState(null);
  const [analytics, setAnalytics] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    Promise.all([api.get("/admin/dashboard"), api.get("/admin/analytics")]).then(([s, a]) => {
      setSummary(s.data.data);
      setAnalytics(a.data.data);
      setLoading(false);
    });
  }, []);

  if (loading) return <Loading />;

  const deptData = {
    labels: analytics.department_wise_placement.map((d) => d.department),
    datasets: [{ label: "Placements", data: analytics.department_wise_placement.map((d) => d.count), backgroundColor: "#4f46e5" }],
  };

  const statusData = {
    labels: analytics.selection_statistics.map((s) => s.status),
    datasets: [{
      data: analytics.selection_statistics.map((s) => s.count),
      backgroundColor: ["#4f46e5", "#0ea5e9", "#16a34a", "#dc2626", "#d97706", "#8b5cf6", "#64748b"],
    }],
  };

  return (
    <div>
      <h4 className="fw-bold mb-4">Admin Dashboard</h4>

      <div className="row g-3 mb-4">
        <div className="col-6 col-md-3"><StatCard title="Total Students" value={summary.total_students} icon={<FiUsers />} color="#4f46e5" /></div>
        <div className="col-6 col-md-3"><StatCard title="Total Companies" value={summary.total_companies} icon={<FiBriefcase />} color="#0ea5e9" /></div>
        <div className="col-6 col-md-3"><StatCard title="Active Jobs" value={summary.active_jobs} icon={<FiClipboard />} color="#d97706" /></div>
        <div className="col-6 col-md-3"><StatCard title="Applications" value={summary.total_applications} icon={<FiClipboard />} color="#8b5cf6" /></div>
        <div className="col-6 col-md-3"><StatCard title="Interviews" value={summary.total_interviews} icon={<FiCalendar />} color="#64748b" /></div>
        <div className="col-6 col-md-3"><StatCard title="Placed Students" value={summary.placed_students} icon={<FiAward />} color="#16a34a" /></div>
        <div className="col-6 col-md-3"><StatCard title="Placement %" value={summary.placement_percentage} suffix="%" icon={<FiTrendingUp />} color="#dc2626" /></div>
        <div className="col-6 col-md-3"><StatCard title="Avg. Package" value={analytics.average_package} suffix=" LPA" icon={<FiTrendingUp />} color="#4f46e5" /></div>
      </div>

      <div className="row g-3">
        <div className="col-md-7">
          <div className="card-soft p-3">
            <h6 className="fw-bold mb-3">Department-wise Placement</h6>
            {analytics.department_wise_placement.length === 0 ? (
              <p className="text-muted small">No placement data yet.</p>
            ) : (
              <Bar data={deptData} options={{ plugins: { legend: { display: false } } }} />
            )}
          </div>
        </div>
        <div className="col-md-5">
          <div className="card-soft p-3">
            <h6 className="fw-bold mb-3">Application Status Breakdown</h6>
            {analytics.selection_statistics.length === 0 ? (
              <p className="text-muted small">No application data yet.</p>
            ) : (
              <Doughnut data={statusData} />
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
