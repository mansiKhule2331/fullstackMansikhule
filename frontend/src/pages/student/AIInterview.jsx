import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { FiCpu, FiSend } from "react-icons/fi";
import api from "../../services/api";
import Loading from "../../components/Loading";
import AlertMessage from "../../components/AlertMessage";

export default function AIInterview() {
  const navigate = useNavigate();
  const [jobs, setJobs] = useState([]);
  const [selectedJob, setSelectedJob] = useState("");
  const [session, setSession] = useState(null);
  const [allQuestions, setAllQuestions] = useState([]);
  const [currentIndex, setCurrentIndex] = useState(0);
  const [answer, setAnswer] = useState("");
  const [submitting, setSubmitting] = useState(false);
  const [starting, setStarting] = useState(false);
  const [evaluating, setEvaluating] = useState(false);
  const [error, setError] = useState("");
  const [chatLog, setChatLog] = useState([]);

  useEffect(() => {
    api.get("/jobs").then((res) => setJobs(res.data.data || []));
  }, []);

  const startInterview = async () => {
    setStarting(true);
    setError("");
    try {
      const res = await api.post("/ai/interview/start", selectedJob ? { job_id: selectedJob } : {});
      const { session_id, questions } = res.data.data;
      const combined = [
        ...questions.technical_questions.map((q) => ({ text: q, is_technical: true })),
        ...questions.hr_questions.map((q) => ({ text: q, is_technical: false })),
      ];
      setSession(session_id);
      setAllQuestions(combined);
      setCurrentIndex(0);
      setChatLog([{ from: "bot", text: `Let's begin! ${combined[0].text}` }]);
    } catch (err) {
      setError(err.message || "Failed to start interview.");
    } finally {
      setStarting(false);
    }
  };

  const submitAnswer = async () => {
    if (!answer.trim()) return;
    setSubmitting(true);
    setError("");
    const question = allQuestions[currentIndex];
    try {
      await api.post("/ai/interview/answer", {
        session_id: session, question: question.text, answer, is_technical: question.is_technical,
      });
      const updatedLog = [...chatLog, { from: "user", text: answer }];
      setAnswer("");

      const nextIndex = currentIndex + 1;
      if (nextIndex < allQuestions.length) {
        updatedLog.push({ from: "bot", text: allQuestions[nextIndex].text });
        setCurrentIndex(nextIndex);
        setChatLog(updatedLog);
      } else {
        updatedLog.push({ from: "bot", text: "That's the end of the interview! Generating your evaluation..." });
        setChatLog(updatedLog);
        await finishInterview();
      }
    } catch (err) {
      setError(err.message || "Failed to submit answer.");
    } finally {
      setSubmitting(false);
    }
  };

  const finishInterview = async () => {
    setEvaluating(true);
    try {
      const res = await api.post("/ai/interview/evaluate", { session_id: session });
      navigate("/student/ai-interview-result", { state: { report: res.data.data } });
    } catch (err) {
      setError(err.message || "Failed to evaluate interview.");
    } finally {
      setEvaluating(false);
    }
  };

  return (
    <div>
      <h4 className="fw-bold mb-1 d-flex align-items-center gap-2"><FiCpu /> AI Preliminary Interview</h4>
      <p className="text-muted mb-4">
        Practice with technical and HR questions tailored to a job of your choice. Answers are
        evaluated by a local NLP model — not a human recruiter.
      </p>
      <AlertMessage type="danger" message={error} onClose={() => setError("")} />

      {!session ? (
        <div className="card-soft p-4" style={{ maxWidth: 500 }}>
          <label className="form-label">Choose a job to tailor your interview (optional)</label>
          <select className="form-select mb-3" value={selectedJob} onChange={(e) => setSelectedJob(e.target.value)}>
            <option value="">General Interview</option>
            {jobs.map((j) => (
              <option key={j._id} value={j._id}>{j.title}</option>
            ))}
          </select>
          <button className="btn btn-primary w-100" onClick={startInterview} disabled={starting}>
            {starting ? "Starting..." : "Start Interview"}
          </button>
        </div>
      ) : (
        <div className="card-soft p-4">
          <div style={{ maxHeight: 400, overflowY: "auto" }} className="mb-3">
            {chatLog.map((msg, idx) => (
              <div key={idx} className={`d-flex mb-2 ${msg.from === "user" ? "justify-content-end" : "justify-content-start"}`}>
                <div
                  className={`p-2 px-3 rounded-3 ${msg.from === "user" ? "bg-primary text-white" : "bg-light"}`}
                  style={{ maxWidth: "75%" }}
                >
                  {msg.text}
                </div>
              </div>
            ))}
          </div>

          {evaluating ? (
            <Loading label="Generating your AI evaluation..." />
          ) : currentIndex < allQuestions.length ? (
            <div className="d-flex gap-2">
              <textarea
                className="form-control"
                rows="2"
                placeholder="Type your answer..."
                value={answer}
                onChange={(e) => setAnswer(e.target.value)}
              />
              <button className="btn btn-primary d-flex align-items-center" onClick={submitAnswer} disabled={submitting}>
                <FiSend />
              </button>
            </div>
          ) : null}
        </div>
      )}
    </div>
  );
}
