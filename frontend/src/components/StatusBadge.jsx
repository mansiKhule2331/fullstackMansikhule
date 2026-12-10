const STATUS_COLORS = {
  Applied: "secondary",
  "Under Review": "info",
  Shortlisted: "primary",
  Rejected: "danger",
  "Not Selected": "danger",
  "Interview Scheduled": "warning",
  Selected: "success",
  Confirmed: "success",
  Scheduled: "warning",
  Completed: "success",
  Cancelled: "danger",
  Rescheduled: "info",
  open: "success",
  active: "success",
  pending: "warning",
  approved: "success",
  rejected: "danger",
  closed: "secondary",
};

export default function StatusBadge({ status }) {
  const color = STATUS_COLORS[status] || "secondary";
  return <span className={`badge badge-pill bg-${color}`}>{status}</span>;
}
