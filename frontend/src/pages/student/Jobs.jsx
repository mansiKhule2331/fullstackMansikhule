import { useEffect, useState } from "react";
import api from "../../services/api";
import JobCard from "../../components/JobCard";
import Loading from "../../components/Loading";

export default function Jobs() {
  const [jobs, setJobs] = useState([]);
  const [loading, setLoading] = useState(true);
  const [search, setSearch] = useState("");

  useEffect(() => {
    api.get("/jobs").then((res) => {
      setJobs(res.data.data || []);
      setLoading(false);
    });
  }, []);

  const filtered = jobs.filter(
    (j) =>
      j.title.toLowerCase().includes(search.toLowerCase()) ||
      j.location?.toLowerCase().includes(search.toLowerCase())
  );

  if (loading) return <Loading />;

  return (
    <div>
      <div className="d-flex justify-content-between align-items-center mb-4">
        <h4 className="fw-bold mb-0">Browse Jobs</h4>
        <input
          className="form-control"
          style={{ maxWidth: 280 }}
          placeholder="Search by title or location..."
          value={search}
          onChange={(e) => setSearch(e.target.value)}
        />
      </div>

      {filtered.length === 0 ? (
        <p className="text-muted">No jobs found.</p>
      ) : (
        <div className="row g-3">
          {filtered.map((job) => (
            <div className="col-md-4" key={job._id}>
              <JobCard job={job} linkPrefix="/student/jobs" />
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
