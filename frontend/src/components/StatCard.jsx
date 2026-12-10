export default function StatCard({ title, value, icon, color = "#4f46e5", suffix = "" }) {
  return (
    <div className="stat-card d-flex align-items-center gap-3">
      <div className="stat-icon" style={{ background: color }}>
        {icon}
      </div>
      <div>
        <div className="stat-value">
          {value}
          {suffix}
        </div>
        <div className="text-muted small">{title}</div>
      </div>
    </div>
  );
}
