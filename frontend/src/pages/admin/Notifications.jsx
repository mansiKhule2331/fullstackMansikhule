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

  if (loading) return <Loading />;

  return (
    <div>
      <h4 className="fw-bold mb-4">Notifications</h4>
      {notifications.length === 0 ? (
        <p className="text-muted">No notifications yet.</p>
      ) : (
        <div className="card-soft p-3">
          {notifications.map((n) => (
            <div key={n._id} className="border-bottom py-3">
              <div className="fw-semibold small">{n.title}</div>
              <div className="text-muted small">{n.message}</div>
              <div className="text-muted" style={{ fontSize: "0.72rem" }}>
                {new Date(n.created_at).toLocaleString()}
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
