import { Routes, Route } from "react-router-dom";

import ProtectedRoute from "./components/ProtectedRoute";

import Home from "./pages/Home";
import About from "./pages/About";
import Contact from "./pages/Contact";

import Login from "./pages/auth/Login";
import Register from "./pages/auth/Register";
import StudentRegister from "./pages/auth/StudentRegister";
import RecruiterRegister from "./pages/auth/RecruiterRegister";

import StudentLayout from "./layouts/StudentLayout";
import RecruiterLayout from "./layouts/RecruiterLayout";
import AdminLayout from "./layouts/AdminLayout";

// Student pages
import StudentDashboard from "./pages/student/Dashboard";
import StudentProfile from "./pages/student/Profile";
import StudentResume from "./pages/student/Resume";
import StudentResumeAnalysis from "./pages/student/ResumeAnalysis";
import StudentJobs from "./pages/student/Jobs";
import StudentJobDetails from "./pages/student/JobDetails";
import StudentRecommendations from "./pages/student/Recommendations";
import StudentApplications from "./pages/student/Applications";
import StudentInterviews from "./pages/student/Interviews";
import StudentAIInterview from "./pages/student/AIInterview";
import StudentAIInterviewResult from "./pages/student/AIInterviewResult";
import StudentNotifications from "./pages/student/Notifications";
import StudentPlacement from "./pages/student/Placement";

// Recruiter pages
import RecruiterDashboard from "./pages/recruiter/Dashboard";
import RecruiterProfile from "./pages/recruiter/Profile";
import RecruiterJobs from "./pages/recruiter/Jobs";
import RecruiterCreateJob from "./pages/recruiter/CreateJob";
import RecruiterApplications from "./pages/recruiter/Applications";
import RecruiterCandidateDetails from "./pages/recruiter/CandidateDetails";
import RecruiterScreening from "./pages/recruiter/Screening";
import RecruiterInterviews from "./pages/recruiter/Interviews";
import RecruiterSelection from "./pages/recruiter/Selection";

// Admin pages
import AdminDashboard from "./pages/admin/Dashboard";
import AdminStudents from "./pages/admin/Students";
import AdminCompanies from "./pages/admin/Companies";
import AdminJobs from "./pages/admin/Jobs";
import AdminApplications from "./pages/admin/Applications";
import AdminInterviews from "./pages/admin/Interviews";
import AdminPlacements from "./pages/admin/Placements";
import AdminNotifications from "./pages/admin/Notifications";
import AdminReports from "./pages/admin/Reports";
import AdminAnalytics from "./pages/admin/Analytics";

export default function App() {
  return (
    <Routes>
      {/* Public pages */}
      <Route path="/" element={<Home />} />
      <Route path="/about" element={<About />} />
      <Route path="/contact" element={<Contact />} />

      {/* Auth pages */}
      <Route path="/login" element={<Login />} />
      <Route path="/register" element={<Register />} />
      <Route path="/register/student" element={<StudentRegister />} />
      <Route path="/register/recruiter" element={<RecruiterRegister />} />

      {/* Student routes */}
      <Route
        path="/student"
        element={
          <ProtectedRoute allowedRoles={["student"]}>
            <StudentLayout />
          </ProtectedRoute>
        }
      >
        <Route path="dashboard" element={<StudentDashboard />} />
        <Route path="profile" element={<StudentProfile />} />
        <Route path="resume" element={<StudentResume />} />
        <Route path="resume-analysis" element={<StudentResumeAnalysis />} />
        <Route path="jobs" element={<StudentJobs />} />
        <Route path="jobs/:jobId" element={<StudentJobDetails />} />
        <Route path="recommendations" element={<StudentRecommendations />} />
        <Route path="applications" element={<StudentApplications />} />
        <Route path="interviews" element={<StudentInterviews />} />
        <Route path="ai-interview" element={<StudentAIInterview />} />
        <Route path="ai-interview-result" element={<StudentAIInterviewResult />} />
        <Route path="notifications" element={<StudentNotifications />} />
        <Route path="placement" element={<StudentPlacement />} />
      </Route>

      {/* Recruiter routes */}
      <Route
        path="/recruiter"
        element={
          <ProtectedRoute allowedRoles={["recruiter"]}>
            <RecruiterLayout />
          </ProtectedRoute>
        }
      >
        <Route path="dashboard" element={<RecruiterDashboard />} />
        <Route path="profile" element={<RecruiterProfile />} />
        <Route path="jobs" element={<RecruiterJobs />} />
        <Route path="jobs/create" element={<RecruiterCreateJob />} />
        <Route path="applications" element={<RecruiterApplications />} />
        <Route path="candidates/:studentId" element={<RecruiterCandidateDetails />} />
        <Route path="screening" element={<RecruiterScreening />} />
        <Route path="interviews" element={<RecruiterInterviews />} />
        <Route path="selection" element={<RecruiterSelection />} />
      </Route>

      {/* Admin routes */}
      <Route
        path="/admin"
        element={
          <ProtectedRoute allowedRoles={["admin"]}>
            <AdminLayout />
          </ProtectedRoute>
        }
      >
        <Route path="dashboard" element={<AdminDashboard />} />
        <Route path="students" element={<AdminStudents />} />
        <Route path="companies" element={<AdminCompanies />} />
        <Route path="jobs" element={<AdminJobs />} />
        <Route path="applications" element={<AdminApplications />} />
        <Route path="interviews" element={<AdminInterviews />} />
        <Route path="placements" element={<AdminPlacements />} />
        <Route path="notifications" element={<AdminNotifications />} />
        <Route path="reports" element={<AdminReports />} />
        <Route path="analytics" element={<AdminAnalytics />} />
      </Route>

      {/* Fallback */}
      <Route path="*" element={<Home />} />
    </Routes>
  );
}
