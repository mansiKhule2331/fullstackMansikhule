import { FiMenu, FiLogOut, FiBell } from "react-icons/fi";
import { useNavigate, Link } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

export default function Navbar({ onToggleSidebar }) {
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate("/login");
  };

  return (
    <header className="topbar">
      <div className="d-flex align-items-center gap-3">
        <button className="btn btn-light d-md-none" onClick={onToggleSidebar}>
          <FiMenu />
        </button>
        <span className="fw-semibold text-capitalize">{user?.role} Panel</span>
      </div>
      <div className="d-flex align-items-center gap-3">
        <Link to={`/${user?.role}/notifications`} className="btn btn-light btn-sm position-relative">
          <FiBell />
        </Link>
        <div className="text-end d-none d-sm-block">
          <div className="fw-semibold small">{user?.name}</div>
          <div className="text-muted" style={{ fontSize: "0.75rem" }}>
            {user?.email}
          </div>
        </div>
        <button className="btn btn-outline-danger btn-sm d-flex align-items-center gap-1" onClick={handleLogout}>
          <FiLogOut /> Logout
        </button>
      </div>
    </header>
  );
}
