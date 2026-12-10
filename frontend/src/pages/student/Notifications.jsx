import { useEffect, useState } from "react";
import api from "../../services/api";
import Loading from "../../components/Loading";
import { useAuth } from "../../context/AuthContext";

export default function Notifications() {
  const { user } = useAuth();
  const [notifications, setNotifications] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api.get(`/notifications/${user.id}`).then((res) => {
      setNotifications(res.data.data || []);
      setLoading(false);
    });
  }, [user.id]);

  const markRead = async (id) => {
    await api.put(`/notifications/${id}/read`);
    setNotifications((prev) => prev.map((n) => (n._id === id ? { ...n, is_read: true } : n)));
  };

  if (loading) return <Loading />;

  return (
    <div>
      <h4 className="fw-bold mb-4">Notifications</h4>
      {notifications.length === 0 ? (
        <p className="text-muted">No notifications yet.</p>
      ) : (
        <div className="card-soft p-3">
          {notifications.map((n) => (
            <div
              key={n._id}
              className={`d-flex justify-content-between align-items-start border-bottom py-3 ${n.is_read ? "opacity-75" : ""}`}
            >
              <div>
                <div className="fw-semibold small">{n.title}</div>
                <div className="text-muted small">{n.message}</div>
                <div className="text-muted" style={{ fontSize: "0.72rem" }}>
                  {new Date(n.created_at).toLocaleString()}
                </div>
              </div>
              {!n.is_read && (
                <button className="btn btn-sm btn-outline-secondary" onClick={() => markRead(n._id)}>
                  Mark read
                </button>
              )}
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
