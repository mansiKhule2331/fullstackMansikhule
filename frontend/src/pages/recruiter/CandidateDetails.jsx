import { useEffect, useState } from "react";
import { useParams, Link } from "react-router-dom";
import api from "../../services/api";
import Loading from "../../components/Loading";

export default function CandidateDetails() {
  const { studentId } = useParams();
  const [student, setStudent] = useState(null);
  const [resume, setResume] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const load = async () => {
      const studentRes = await api.get(`/students/${studentId}`);
      setStudent(studentRes.data.data);
      try {
        const resumeRes = await api.get(`/resume/student/${studentId}`);
        setResume(resumeRes.data.data);
      } catch {
        setResume(null);
      } finally {
        setLoading(false);
      }
    };
    load();
  }, [studentId]);

  if (loading) return <Loading />;
  if (!student) return <p className="text-muted">Candidate not found.</p>;

  return (
    <div>
      <Link to="/recruiter/applications" className="btn btn-sm btn-outline-secondary mb-3">← Back to Applications</Link>
      <h4 className="fw-bold mb-1">{student.name}</h4>
      <p className="text-muted mb-4">{student.email}</p>

      <div className="row g-3">
        <div className="col-md-6">
          <div className="card-soft p-4 h-100">
            <h6 className="fw-bold mb-3">Academic Profile</h6>
            <div className="row small">
              <div className="col-6 mb-2"><span className="text-muted">Roll No:</span> {student.roll_no}</div>
              <div className="col-6 mb-2"><span className="text-muted">Course:</span> {student.course}</div>
              <div className="col-6 mb-2"><span className="text-muted">Department:</span> {student.department}</div>
              <div className="col-6 mb-2"><span className="text-muted">CGPA:</span> {student.cgpa}</div>
              <div className="col-6 mb-2"><span className="text-muted">10th %:</span> {student.tenth_percentage}</div>
              <div className="col-6 mb-2"><span className="text-muted">12th %:</span> {student.twelfth_percentage}</div>
              <div className="col-6 mb-2"><span className="text-muted">Backlogs:</span> {student.backlogs}</div>
              <div className="col-6 mb-2"><span className="text-muted">Phone:</span> {student.phone}</div>
            </div>
            <h6 className="fw-bold small mt-3">Skills</h6>
            {(student.skills || []).map((s) => (
              <span key={s} className="badge bg-light text-dark border me-1 mb-1">{s}</span>
            ))}
          </div>
        </div>

        <div className="col-md-6">
          <div className="card-soft p-4 h-100">
            <h6 className="fw-bold mb-3">Resume</h6>
            {!resume ? (
              <p className="text-muted small mb-0">This candidate has not uploaded a resume.</p>
            ) : (
              <>
                <div className="small mb-2"><span className="text-muted">Extracted Name:</span> {resume.name}</div>
                <div className="small mb-2"><span className="text-muted">Extracted Email:</span> {resume.email}</div>
                <div className="small mb-2"><span className="text-muted">Extracted Phone:</span> {resume.phone}</div>
                <h6 className="fw-bold small mt-3">Skills (from resume)</h6>
                {(resume.skills || []).map((s) => (
                  <span key={s} className="badge bg-light text-dark border me-1 mb-1">{s}</span>
                ))}
                <h6 className="fw-bold small mt-3">Education</h6>
                <p className="small text-muted">{resume.education || "Not extracted"}</p>
                <h6 className="fw-bold small mt-3">Projects</h6>
                <p className="small text-muted">{resume.projects || "Not extracted"}</p>
                <h6 className="fw-bold small mt-3">Experience</h6>
                <p className="small text-muted">{resume.experience || "Not extracted"}</p>
              </>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
