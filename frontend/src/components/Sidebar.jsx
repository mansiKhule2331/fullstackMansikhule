import { NavLink } from "react-router-dom";
import {
  FiHome, FiUser, FiFileText, FiBriefcase, FiTarget, FiClipboard,
  FiCalendar, FiCpu, FiBell, FiAward, FiUsers, FiPieChart, FiCheckSquare,
} from "react-icons/fi";

const MENUS = {
  student: [
    { to: "/student/dashboard", label: "Dashboard", icon: <FiHome /> },
    { to: "/student/profile", label: "Profile", icon: <FiUser /> },
    { to: "/student/resume", label: "Resume", icon: <FiFileText /> },
    { to: "/student/jobs", label: "Browse Jobs", icon: <FiBriefcase /> },
    { to: "/student/recommendations", label: "Recommendations", icon: <FiTarget /> },
    { to: "/student/applications", label: "Applications", icon: <FiClipboard /> },
    { to: "/student/interviews", label: "Interviews", icon: <FiCalendar /> },
    { to: "/student/ai-interview", label: "AI Interview", icon: <FiCpu /> },
    { to: "/student/placement", label: "Placement", icon: <FiAward /> },
    { to: "/student/notifications", label: "Notifications", icon: <FiBell /> },
  ],
  recruiter: [
    { to: "/recruiter/dashboard", label: "Dashboard", icon: <FiHome /> },
    { to: "/recruiter/profile", label: "Company Profile", icon: <FiUser /> },
    { to: "/recruiter/jobs", label: "Jobs", icon: <FiBriefcase /> },
    { to: "/recruiter/applications", label: "Applications", icon: <FiClipboard /> },
    { to: "/recruiter/screening", label: "AI Screening", icon: <FiCpu /> },
    { to: "/recruiter/interviews", label: "Interviews", icon: <FiCalendar /> },
    { to: "/recruiter/selection", label: "Selection", icon: <FiCheckSquare /> },
  ],
  admin: [
    { to: "/admin/dashboard", label: "Dashboard", icon: <FiHome /> },
    { to: "/admin/students", label: "Students", icon: <FiUsers /> },
    { to: "/admin/companies", label: "Companies", icon: <FiBriefcase /> },
    { to: "/admin/jobs", label: "Jobs", icon: <FiClipboard /> },
    { to: "/admin/applications", label: "Applications", icon: <FiFileText /> },
    { to: "/admin/interviews", label: "Interviews", icon: <FiCalendar /> },
    { to: "/admin/placements", label: "Placements", icon: <FiAward /> },
    { to: "/admin/reports", label: "Reports", icon: <FiPieChart /> },
    { to: "/admin/analytics", label: "Analytics", icon: <FiTarget /> },
    { to: "/admin/notifications", label: "Notifications", icon: <FiBell /> },
  ],
};

export default function Sidebar({ role, open }) {
  const items = MENUS[role] || [];
  return (
    <aside className={`sidebar ${open ? "open" : ""}`}>
      <div className="brand">🎓 Placement Portal</div>
      <nav className="d-flex flex-column">
        {items.map((item) => (
          <NavLink
            key={item.to}
            to={item.to}
            className={({ isActive }) => `nav-link ${isActive ? "active" : ""}`}
          >
            {item.icon} {item.label}
          </NavLink>
        ))}
      </nav>
    </aside>
  );
}
