import { useEffect, useState } from "react";
import api from "../../services/api";
import Loading from "../../components/Loading";
import StatCard from "../../components/StatCard";
import { Bar, Pie } from "react-chartjs-2";
import { FiUsers, FiTrendingUp, FiAward, FiDollarSign } from "react-icons/fi";
import {
  Chart as ChartJS, CategoryScale, LinearScale, BarElement, ArcElement, Tooltip, Legend,
} from "chart.js";

ChartJS.register(CategoryScale, LinearScale, BarElement, ArcElement, Tooltip, Legend);

export default function Analytics() {
  const [analytics, setAnalytics] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api.get("/admin/analytics").then((res) => {
      setAnalytics(res.data.data);
      setLoading(false);
    });
  }, []);

  if (loading) return <Loading />;

  const companyData = {
    labels: analytics.company_wise_placement.map((c) => c.company),
    datasets: [{ label: "Placements", data: analytics.company_wise_placement.map((c) => c.count), backgroundColor: "#0ea5e9" }],
  };

  const appsPerJobData = {
    labels: analytics.applications_per_job.map((j) => j.job_title),
    datasets: [{
      data: analytics.applications_per_job.map((j) => j.count),
      backgroundColor: ["#4f46e5", "#0ea5e9", "#16a34a", "#dc2626", "#d97706", "#8b5cf6", "#64748b", "#ec4899"],
    }],
  };

  return (
    <div>
      <h4 className="fw-bold mb-4">Analytics</h4>

      <div className="row g-3 mb-4">
        <div className="col-6 col-md-3"><StatCard title="Total Students" value={analytics.total_students} icon={<FiUsers />} color="#4f46e5" /></div>
        <div className="col-6 col-md-3"><StatCard title="Placed" value={analytics.placed_students} icon={<FiAward />} color="#16a34a" /></div>
        <div className="col-6 col-md-3"><StatCard title="Unplaced" value={analytics.unplaced_students} icon={<FiUsers />} color="#dc2626" /></div>
        <div className="col-6 col-md-3"><StatCard title="Placement %" value={analytics.placement_percentage} suffix="%" icon={<FiTrendingUp />} color="#d97706" /></div>
        <div className="col-6 col-md-3"><StatCard title="Avg. Package" value={analytics.average_package} suffix=" LPA" icon={<FiDollarSign />} color="#0ea5e9" /></div>
        <div className="col-6 col-md-3"><StatCard title="Highest Package" value={analytics.highest_package} suffix=" LPA" icon={<FiDollarSign />} color="#8b5cf6" /></div>
      </div>

      <div className="row g-3">
        <div className="col-md-7">
          <div className="card-soft p-3">
            <h6 className="fw-bold mb-3">Company-wise Placement</h6>
            {analytics.company_wise_placement.length === 0 ? (
              <p className="text-muted small">No placement data yet.</p>
            ) : (
              <Bar data={companyData} options={{ plugins: { legend: { display: false } } }} />
            )}
          </div>
        </div>
        <div className="col-md-5">
          <div className="card-soft p-3">
            <h6 className="fw-bold mb-3">Applications per Job</h6>
            {analytics.applications_per_job.length === 0 ? (
              <p className="text-muted small">No application data yet.</p>
            ) : (
              <Pie data={appsPerJobData} />
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
