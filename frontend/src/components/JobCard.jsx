import { Link } from "react-router-dom";
import { FiMapPin, FiBriefcase, FiClock } from "react-icons/fi";
import StatusBadge from "./StatusBadge";

export default function JobCard({ job, linkPrefix = "/student/jobs", matchScore }) {
  return (
    <div className="card-soft job-card p-3 h-100 d-flex flex-column">
      <div className="d-flex justify-content-between align-items-start mb-2">
        <h6 className="fw-bold mb-0">{job.title}</h6>
        {job.status && <StatusBadge status={job.status} />}
      </div>
      <div className="text-muted small mb-2">{job.company_name || job.company?.company_name}</div>

      <div className="d-flex flex-wrap gap-3 text-muted small mb-2">
        {job.location && (
          <span className="d-flex align-items-center gap-1">
            <FiMapPin /> {job.location}
          </span>
        )}
        {job.job_type && (
          <span className="d-flex align-items-center gap-1">
            <FiBriefcase /> {job.job_type}
          </span>
        )}
        {job.deadline && (
          <span className="d-flex align-items-center gap-1">
            <FiClock /> {job.deadline}
          </span>
        )}
      </div>

      {job.required_skills?.length > 0 && (
        <div className="mb-2">
          {job.required_skills.slice(0, 4).map((skill) => (
            <span key={skill} className="badge bg-light text-dark border me-1 mb-1">
              {skill}
            </span>
          ))}
        </div>
      )}

      {matchScore !== undefined && (
        <div className="mb-2">
          <div className="d-flex justify-content-between small mb-1">
            <span>AI Match Score</span>
            <span className="fw-semibold">{matchScore}%</span>
          </div>
          <div className="progress progress-thin">
            <div
              className="progress-bar bg-primary"
              style={{ width: `${matchScore}%` }}
            ></div>
          </div>
        </div>
      )}

      <div className="mt-auto pt-2">
        <Link to={`${linkPrefix}/${job._id || job.job_id}`} className="btn btn-sm btn-outline-primary w-100">
          View Details
        </Link>
      </div>
    </div>
  );
}
