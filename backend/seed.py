"""
seed.py
--------
Populates the MongoDB database with realistic demo data:
1 admin, 5 students, 3 recruiters/companies, 8 jobs, plus sample
applications, interviews, notifications, and placements.

Run with: python seed.py
WARNING: this clears existing data in all collections first.
"""
import bcrypt
from datetime import datetime, timedelta, timezone

from db import (
    users_col, students_col, companies_col, jobs_col, applications_col,
    resumes_col, resume_analysis_col, recommendations_col, interviews_col,
    ai_interviews_col, notifications_col, placements_col, init_indexes,
)


def hash_pw(pw):
    return bcrypt.hashpw(pw.encode("utf-8"), bcrypt.gensalt())


def now():
    return datetime.now(timezone.utc)


def clear_all():
    for col in [
        users_col, students_col, companies_col, jobs_col, applications_col,
        resumes_col, resume_analysis_col, recommendations_col, interviews_col,
        ai_interviews_col, notifications_col, placements_col,
    ]:
        col.delete_many({})


def seed():
    clear_all()
    print("Cleared existing collections.")

    # ---- Admin ----
    admin_id = users_col.insert_one({
        "name": "Placement Officer",
        "email": "admin@campus.edu",
        "password": hash_pw("Admin@123"),
        "role": "admin",
        "status": "active",
        "created_at": now(),
    }).inserted_id
    print("Created admin: admin@campus.edu / Admin@123")

    # ---- Students ----
    students_data = [
        dict(name="Aarav Sharma", email="aarav.sharma@student.edu", roll_no="MCA21001",
             course="MCA", department="Computer Applications", academic_year="2024-2026",
             cgpa=8.4, tenth_percentage=88, twelfth_percentage=85, backlogs=0,
             skills=["python", "flask", "mongodb", "react", "git"],
             phone="9876500001", address="Pune, Maharashtra"),
        dict(name="Diya Patel", email="diya.patel@student.edu", roll_no="MCA21002",
             course="MCA", department="Computer Applications", academic_year="2024-2026",
             cgpa=9.1, tenth_percentage=92, twelfth_percentage=90, backlogs=0,
             skills=["java", "spring boot", "mysql", "docker", "aws"],
             phone="9876500002", address="Mumbai, Maharashtra"),
        dict(name="Rohan Verma", email="rohan.verma@student.edu", roll_no="MCA21003",
             course="MCA", department="Computer Applications", academic_year="2024-2026",
             cgpa=7.2, tenth_percentage=79, twelfth_percentage=76, backlogs=1,
             skills=["javascript", "react", "node.js", "mongodb"],
             phone="9876500003", address="Nagpur, Maharashtra"),
        dict(name="Ishita Rao", email="ishita.rao@student.edu", roll_no="MCA21004",
             course="MCA", department="Computer Applications", academic_year="2024-2026",
             cgpa=8.8, tenth_percentage=90, twelfth_percentage=88, backlogs=0,
             skills=["python", "machine learning", "pandas", "scikit-learn", "sql"],
             phone="9876500004", address="Bengaluru, Karnataka"),
        dict(name="Karan Mehta", email="karan.mehta@student.edu", roll_no="MCA21005",
             course="MCA", department="Computer Applications", academic_year="2024-2026",
             cgpa=6.5, tenth_percentage=72, twelfth_percentage=70, backlogs=2,
             skills=["c++", "data structures", "algorithms"],
             phone="9876500005", address="Delhi"),
        dict(name="Priya Singh", email="priya.singh@student.edu", roll_no="MCA21006",
             course="MCA", department="Computer Applications", academic_year="2024-2026",
             cgpa=8.9, tenth_percentage=91, twelfth_percentage=89, backlogs=0,
             skills=["python", "django", "postgresql", "redis", "kubernetes"],
             phone="9876500006", address="Chennai, Tamil Nadu"),
        dict(name="Aditya Joshi", email="aditya.joshi@student.edu", roll_no="MCA21007",
             course="MCA", department="Computer Applications", academic_year="2024-2026",
             cgpa=7.8, tenth_percentage=85, twelfth_percentage=83, backlogs=1,
             skills=["java", "spring boot", "mysql", "docker", "aws"],
             phone="9876500007", address="Hyderabad, Telangana"),
        dict(name="Sneha Kapoor", email="sneha.kapoor@student.edu", roll_no="MCA21008",
             course="MCA", department="Computer Applications", academic_year="2024-2026",
             cgpa=9.1, tenth_percentage=92, twelfth_percentage=90, backlogs=0,
             skills=["python", "flask", "mongodb", "elasticsearch", "gcp"],
             phone="9876500008", address="Kolkata, West Bengal"),
        dict(name="Vikram Desai", email="vikram.desai@student.edu", roll_no="MCA21009",
             course="MCA", department="Computer Applications", academic_year="2024-2026",
             cgpa=8.5, tenth_percentage=88, twelfth_percentage=86, backlogs=0,
             skills=["c++", "data structures", "algorithms", "qt", "opencv"],
             phone="9876500009", address="Mumbai, Maharashtra"),
        dict(name="Ananya Reddy", email="ananya.reddy@student.edu", roll_no="MCA21010",
             course="MCA", department="Computer Applications", academic_year="2024-2026",
             cgpa=8.7, tenth_percentage=90, twelfth_percentage=88, backlogs=0,
             skills=["javascript", "react", "node.js", "express", "mongodb"],
             phone="9876500010", address="Delhi, National Capital Territory"),
        dict(name="Raghav Malhotra", email="raghav.malhotra@student.edu", roll_no="MCA21011",
             course="MCA", department="Computer Applications", academic_year="2024-2026",
             cgpa=8.3, tenth_percentage=87, twelfth_percentage=85, backlogs=2,
             skills=["python", "pandas", "numpy", "scikit-learn", "tensorflow"],
             phone="9876500011", address="Bangalore, Karnataka"),
        dict(name="Isha Sharma", email="isha.sharma@student.edu", roll_no="MCA21012",
             course="MCA", department="Computer Applications", academic_year="2024-2026",
             cgpa=8.9, tenth_percentage=92, twelfth_percentage=90, backlogs=0,
             skills=["ui design", "ux design", "figma"],
             phone="9876500012", address="Chennai, Tamil Nadu"),
        dict(name="Aditya Kapoor", email="aditya.kapoor@student.edu", roll_no="MCA21013",
             course="MCA", department="Computer Applications", academic_year="2024-2026",
             cgpa=8.6, tenth_percentage=89, twelfth_percentage=87, backlogs=1,
             skills=["java", "spring", "hibernate"],
             phone="9876500013", address="Hyderabad, Telangana"),
        dict(name="Sanya Mehta", email="sanya.mehta@student.edu", roll_no="MCA21014",
             course="MCA", department="Computer Applications", academic_year="2024-2026",
             cgpa=8.8, tenth_percentage=91, twelfth_percentage=89, backlogs=0,
             skills=["python", "django", "postgresql"],
             phone="9876500014", address="Kolkata, West Bengal"),
        dict(name="Rohan Reddy", email="rohan.reddy@student.edu", roll_no="MCA21015",
             course="MCA", department="Computer Applications", academic_year="2024-2026",
             cgpa=8.5, tenth_percentage=88, twelfth_percentage=86, backlogs=1,
             skills=["c++", "algorithm", "data structures"],
             phone="9876500015", address="Delhi, National Capital Territory"),
        dict(name="Ananya Sharma", email="ananya.sharma@student.edu", roll_no="MCA21016",
             course="MCA", department="Computer Applications", academic_year="2024-2026",
             cgpa=8.7, tenth_percentage=90, twelfth_percentage=88, backlogs=0,
             skills=["javascript", "react", "node.js"],
             phone="9876500016", address="Mumbai, Maharashtra"),
        dict(name="Raghav Kapoor", email="raghav.kapoor@student.edu", roll_no="MCA21017",
             course="MCA", department="Computer Applications", academic_year="2024-2026",
             cgpa=8.9, tenth_percentage=92, twelfth_percentage=90, backlogs=0,
             skills=["java", "spring", "hibernate"],
             phone="9876500017", address="Chennai, Tamil Nadu"),
        dict(name="Isha Mehta", email="isha.mehta@student.edu", roll_no="MCA21018",
             course="MCA", department="Computer Applications", academic_year="2024-2026",
             cgpa=8.6, tenth_percentage=89, twelfth_percentage=87, backlogs=0,
             skills=["python", "flask", "mongodb"],
             phone="9876500018", address="Hyderabad, Telangana"),
        dict(name="Aditya Sharma", email="aditya.sharma@student.edu", roll_no="MCA21019",
             course="MCA", department="Computer Applications", academic_year="2024-2026",
             cgpa=8.4, tenth_percentage=87, twelfth_percentage=85, backlogs=2,
             skills=["c", "data structures", "algorithms"],
             phone="9876500019", address="Bangalore, Karnataka"),
        dict(name="Sanya Kapoor", email="sanya.kapoor@student.edu", roll_no="MCA21020",
             course="MCA", department="Computer Applications", academic_year="2024-2026",
             cgpa=8.8, tenth_percentage=91, twelfth_percentage=89, backlogs=0,
             skills=["react", "node.js", "express.js"],
             phone="9876500020", address="Delhi, National Capital Territory"),
        dict(name="Rohan Mehta", email="rohan.mehta@student.edu", roll_no="MCA21021",
             course="MCA", department="Computer Applications", academic_year="2024-2026",
             cgpa=8.5, tenth_percentage=88, twelfth_percentage=86, backlogs=1,
             skills=["java", "spring", "hibernate"],
             phone="9876500021", address="Mumbai, Maharashtra"),
        dict(name="Ananya Kapoor", email="ananya.kapoor@student.edu", roll_no="MCA21022",
             course="MCA", department="Computer Applications", academic_year="2024-2026",
             cgpa=8.7, tenth_percentage=90, twelfth_percentage=88, backlogs=0,
             skills=["python", "django", "postgresql"],
             phone="9876500022", address="Chennai, Tamil Nadu"),
        dict(name="Raghav Mehta", email="raghav.mehta@student.edu", roll_no="MCA21023",
             course="MCA", department="Computer Applications", academic_year="2024-2026",
             cgpa=8.6, tenth_percentage=89, twelfth_percentage=87, backlogs=0,
             skills=["c++", "algorithm design", "system design"],
             phone="9876500023", address="Kolkata, West Bengal"),
        dict(name="Isha Kapoor", email="isha.kapoor@student.edu", roll_no="MCA21024",
             course="MCA", department="Computer Applications", academic_year="2024-2026",
             cgpa=8.9, tenth_percentage=92, twelfth_percentage=90, backlogs=0,
             skills=["javascript", "react", "node.js"],
             phone="9876500024", address="Hyderabad, Telangana"),
        dict(name="Aditya Mehta", email="aditya.mehta@student.edu", roll_no="MCA21025",
             course="MCA", department="Computer Applications", academic_year="2024-2026",
             cgpa=8.4, tenth_percentage=87, twelfth_percentage=85, backlogs=2,
             skills=["php", "laravel", "mysql"],
             phone="9876500025", address="Bangalore, Karnataka"),
        
    ]

    student_ids = []
    for sdata in students_data:
        uid = users_col.insert_one({
            "name": sdata["name"], "email": sdata["email"], "password": hash_pw("Student@123"),
            "role": "student", "status": "active", "created_at": now(),
        }).inserted_id
        sid = students_col.insert_one({
            "user_id": uid, "roll_no": sdata["roll_no"], "course": sdata["course"],
            "department": sdata["department"], "academic_year": sdata["academic_year"],
            "cgpa": sdata["cgpa"], "tenth_percentage": sdata["tenth_percentage"],
            "twelfth_percentage": sdata["twelfth_percentage"], "backlogs": sdata["backlogs"],
            "skills": sdata["skills"], "certifications": [], "projects": [], "experience": [],
            "phone": sdata["phone"], "address": sdata["address"],
            "created_at": now(), "updated_at": now(),
        }).inserted_id
        student_ids.append((uid, sid, sdata))
    print(f"Created {len(student_ids)} students (password: Student@123)")


    # ---- Recruiters / Companies ----
    companies_data = [
        dict(name="Rajesh Kumar", email="hr@technova.com", company_name="TechNova Solutions",
             industry="Information Technology", location="Pune", website="https://technova.example.com",
             description="A fast-growing software services company specializing in web and cloud applications."),
        dict(name="Sneha Iyer", email="hr@datapeak.com", company_name="DataPeak Analytics",
             industry="Data & AI", location="Bengaluru", website="https://datapeak.example.com",
             description="A data analytics and machine learning consultancy serving enterprise clients."),
        dict(name="Vikram Singh", email="hr="+"finedge.com".replace("hr=", ""), company_name="FinEdge Systems",
             industry="FinTech", location="Mumbai", website="https://finedge.example.com",
             description="A FinTech company building next-generation digital banking platforms."),
        dict(name="Anjali Mehta", email="hr@anjalimehta.com", company_name="Anjali Mehta Consultancy",
             industry="Consulting", location="Delhi", website="https://anjalimehta.example.com",
             description="A management consulting firm providing strategic advice to businesses."),
        dict(name="Rohit Verma", email="hr@rohitverma.com", company_name="Rohit Verma Consultancy",
             industry="Consulting", location="Delhi", website="https://rohitverma.example.com",
             description="A management consulting firm providing strategic advice to businesses."),
        dict(name="Priya Sharma", email="hr@priyasharma.com", company_name="Priya Sharma Consultancy",
             industry="Consulting", location="Delhi", website="https://priyasharma.example.com",
             description="A management consulting firm providing strategic advice to businesses."),
        dict(name="Amit Joshi", email="hr@amitjoshi.com", company_name="Amit Joshi Consultancy",
             industry="Consulting", location="Delhi", website="https://amitjoshi.example.com",
             description="A management consulting firm providing strategic advice to businesses."),
        dict(name="Neha Kapoor", email="hr@nehaKapoor.com", company_name="Neha Kapoor Consultancy",
             industry="Consulting", location="Delhi", website="https://nehaKapoor.example.com",
             description="A management consulting firm providing strategic advice to businesses."),
        dict(name="Siddharth Malhotra", email="hr@siddharthmalhotra.com", company_name="Siddharth Malhotra Consultancy",
             industry="Consulting", location="Delhi", website="https://siddharthmalhotra.example.com",
             description="A management consulting firm providing strategic advice to businesses."),
        dict(name="Kavita Reddy", email="hr@kavitareddy.com", company_name="Kavita Reddy Consultancy",
             industry="Consulting", location="Delhi", website="https://kavitareddy.example.com",
             description="A management consulting firm providing strategic advice to businesses."),
        dict(name="Manish Gupta", email="hr@manishgupta.com", company_name="Manish Gupta Consultancy",
             industry="Consulting", location="Delhi", website="https://manishgupta.example.com",
             description="A management consulting firm providing strategic advice to businesses."),
        dict(name="Ritika Singh", email="hr@ritikasingh.com", company_name="Ritika Singh Consultancy",
             industry="Consulting", location="Delhi", website="https://ritikasingh.example.com",
             description="A management consulting firm providing strategic advice to businesses."),
        dict(name="Vivek Nair", email="hr@viveknair.com", company_name="Vivek Nair Consultancy",
             industry="Consulting", location="Delhi", website="https://viveknair.example.com",
             description="A management consulting firm providing strategic advice to businesses."),
        dict(name="Pooja Sharma", email="hr@poojasharma.com", company_name="Pooja Sharma Consultancy",
             industry="Consulting", location="Delhi", website="https://poojasharma.example.com",
             description="A management consulting firm providing strategic advice to businesses."),
        dict(name="Ankit Verma", email="hr@ankitverma.com", company_name="Ankit Verma Consultancy",
             industry="Consulting", location="Delhi", website="https://ankitverma.example.com",
             description="A management consulting firm providing strategic advice to businesses."),
        dict(name="Sanya Kapoor", email="hr@sanyakapoor.com", company_name="Sanya Kapoor Consultancy",
             industry="Consulting", location="Delhi", website="https://sanyakapoor.example.com",
             description="A management consulting firm providing strategic advice to businesses."),
        dict(name="Rohit Sharma", email="hr@rohitsharma.com", company_name="Rohit Sharma Consultancy",
             industry="Consulting", location="Delhi", website="https://rohitsharma.example.com",
             description="A management consulting firm providing strategic advice to businesses."),
        dict(name="Neha Singh", email="hr@nehasingh.com", company_name="Neha Singh Consultancy",
             industry="Consulting", location="Delhi", website="https://nehasingh.example.com",
             description="A management consulting firm providing strategic advice to businesses."),
        dict(name="Amit Malhotra", email="hr@amitmalhotra.com", company_name="Amit Malhotra Consultancy",
             industry="Consulting", location="Delhi", website="https://amitmalhotra.example.com",
             description="A management consulting firm providing strategic advice to businesses."),
        dict(name="Ritika Kapoor", email="hr@ritikakapoor.com", company_name="Ritika Kapoor Consultancy",
             industry="Consulting", location="Delhi", website="https://ritikakapoor.example.com",
             description="A management consulting firm providing strategic advice to businesses."),
        dict(name="Vivek Sharma", email="hr@viveksharma.com", company_name="Vivek Sharma Consultancy",
             industry="Consulting", location="Delhi", website="https://viveksharma.example.com",
             description="A management consulting firm providing strategic advice to businesses."),
        dict(name="Pooja Kapoor", email="hr@poojakapoor.com", company_name="Pooja Kapoor Consultancy",
             industry="Consulting", location="Delhi", website="https://poojakapoor.example.com",
             description="A management consulting firm providing strategic advice to businesses."),
        dict(name="Ankit Sharma", email="hr@ankitsharma.com", company_name="Ankit Sharma Consultancy",
             industry="Consulting", location="Delhi", website="https://ankitsharma.example.com",
             description="A management consulting firm providing strategic advice to businesses."),
        dict(name="Sanya Sharma", email="hr@sanyasharma.com", company_name="Sanya Sharma Consultancy",
             industry="Consulting", location="Delhi", website="https://sanyasharma.example.com",
             description="A management consulting firm providing strategic advice to businesses."),
        dict(name="Rohit Kapoor", email="hr@rohitkapoor.com", company_name="Rohit Kapoor Consultancy",
             industry="Consulting", location="Delhi", website="https://rohitkapoor.example.com",
             description="A management consulting firm providing strategic advice to businesses."),
        dict(name="Neha Malhotra", email="hr@nehamalhotra.com", company_name="Neha Malhotra Consultancy",
             industry="Consulting", location="Delhi", website="https://nehamalhotra.example.com",
             description="A management consulting firm providing strategic advice to businesses."),
        dict(name="Amit Kapoor", email="hr@amitkapoor.com", company_name="Amit Kapoor Consultancy",
             industry="Consulting", location="Delhi", website="https://amitkapoor.example.com",
             description="A management consulting firm providing strategic advice to businesses."),
        
        

    ]
    # fix a typo-safe email for FinEdge
    companies_data[2]["email"] = "hr@finedge.com"

    company_ids = []
    for cdata in companies_data:
        uid = users_col.insert_one({
            "name": cdata["name"], "email": cdata["email"], "password": hash_pw("Recruiter@123"),
            "role": "recruiter", "status": "active", "created_at": now(),
        }).inserted_id
        cid = companies_col.insert_one({
            "user_id": uid, "company_name": cdata["company_name"], "email": cdata["email"],
            "phone": "9822200000", "industry": cdata["industry"], "location": cdata["location"],
            "website": cdata["website"], "description": cdata["description"],
            "status": "approved", "created_at": now(),
        }).inserted_id
        company_ids.append((uid, cid, cdata))
    print(f"Created {len(company_ids)} companies (password: Recruiter@123)")

    # ---- Jobs ----
    deadline = (now() + timedelta(days=30)).strftime("%Y-%m-%d")
    jobs_data = [
        dict(company=0, title="Python Full Stack Developer",
             description="Build and maintain scalable web applications using Python, Flask and React.",
             required_skills=["python", "flask", "react", "mongodb"], minimum_cgpa=7.0,
             minimum_tenth=70, minimum_twelfth=70, backlog_allowed=1,
             qualification="MCA / B.Tech in Computer Science", experience_required="0-1 years",
             salary="6-8 LPA", location="Pune", job_type="Full-time"),
        dict(company=0, title="Frontend Developer (React)",
             description="Develop responsive, modern user interfaces using React.js and Bootstrap.",
             required_skills=["javascript", "react", "html", "css"], minimum_cgpa=6.5,
             minimum_tenth=65, minimum_twelfth=65, backlog_allowed=1,
             qualification="MCA / BCA", experience_required="0-1 years",
             salary="5-7 LPA", location="Pune", job_type="Full-time"),
        dict(company=1, title="Data Analyst",
             description="Analyze large datasets, build dashboards, and support data-driven decisions.",
             required_skills=["python", "sql", "pandas", "data analysis"], minimum_cgpa=7.5,
             minimum_tenth=75, minimum_twelfth=75, backlog_allowed=0,
             qualification="MCA / M.Sc in Data Science", experience_required="0-1 years",
             salary="7-9 LPA", location="Bengaluru", job_type="Full-time"),
        dict(company=1, title="Machine Learning Engineer",
             description="Design and deploy machine learning models for enterprise clients.",
             required_skills=["python", "machine learning", "scikit-learn", "pandas"], minimum_cgpa=8.0,
             minimum_tenth=80, minimum_twelfth=80, backlog_allowed=0,
             qualification="MCA / M.Tech", experience_required="0-2 years",
             salary="9-12 LPA", location="Bengaluru", job_type="Full-time"),
        dict(company=1, title="AI Research Intern",
             description="Support research on NLP and computer vision projects.",
             required_skills=["python", "nlp", "machine learning"], minimum_cgpa=7.5,
             minimum_tenth=70, minimum_twelfth=70, backlog_allowed=0,
             qualification="MCA / M.Sc", experience_required="0 years",
             salary="25,000/month", location="Bengaluru", job_type="Internship"),
        dict(company=2, title="Java Backend Developer",
             description="Develop secure, scalable backend services for digital banking products.",
             required_skills=["java", "spring boot", "mysql"], minimum_cgpa=7.0,
             minimum_tenth=70, minimum_twelfth=70, backlog_allowed=1,
             qualification="MCA / B.Tech", experience_required="0-1 years",
             salary="8-10 LPA", location="Mumbai", job_type="Full-time"),
        dict(company=2, title="DevOps Engineer",
             description="Manage CI/CD pipelines and cloud infrastructure on AWS.",
             required_skills=["docker", "aws", "linux", "ci/cd"], minimum_cgpa=7.5,
             minimum_tenth=70, minimum_twelfth=70, backlog_allowed=0,
             qualification="MCA / B.Tech", experience_required="0-2 years",
             salary="9-11 LPA", location="Mumbai", job_type="Full-time"),
        dict(company=2, title="QA / Test Engineer",
             description="Design and execute test plans to ensure product quality.",
             required_skills=["testing", "unit testing", "sql"], minimum_cgpa=6.0,
             minimum_tenth=60, minimum_twelfth=60, backlog_allowed=2,
             qualification="MCA / BCA", experience_required="0-1 years",
             salary="4-6 LPA", location="Mumbai", job_type="Full-time"),
        dict(company=0, title="UI/UX Designer",
             description="Design user-friendly interfaces and improve user experience for web applications.",
             required_skills=["ui design", "ux design", "figma", "adobe xd"], minimum_cgpa=6.5,
             minimum_tenth=65, minimum_twelfth=65, backlog_allowed=1,
             qualification="MCA / B.Des", experience_required="0-1 years",
             salary="5-7 LPA", location="Pune", job_type="Full-time"),
        dict(company=1, title="Data Engineer",
             description="Build and maintain data pipelines and ETL processes for analytics.",
             required_skills=["python", "sql", "etl", "data warehousing"], minimum_cgpa=7.5,
             minimum_tenth=75, minimum_twelfth=75, backlog_allowed=0,
             qualification="MCA / M.Sc in Data Science", experience_required="0-2 years",
             salary="8-10 LPA", location="Bengaluru", job_type="Full-time"),
        dict(company=2, title="Cloud Solutions Architect",
             description="Design and implement cloud-based solutions on AWS and Azure.",
             required_skills=["cloud architecture", "aws", "azure", "devops"], minimum_cgpa=8.0,
             minimum_tenth=80, minimum_twelfth=80, backlog_allowed=0,
             qualification="MCA / B.Tech", experience_required="2-4 years",
             salary="12-15 LPA", location="Mumbai", job_type="Full-time"),
        dict(company=0, title="Mobile App Developer (Flutter)",
             description="Develop cross-platform mobile applications using Flutter and Dart.",
             required_skills=["flutter", "dart", "mobile development"], minimum_cgpa=7.0,
             minimum_tenth=70, minimum_twelfth=70, backlog_allowed=1,
             qualification="MCA / B.Tech", experience_required="0-1 years",
             salary="6-8 LPA", location="Pune", job_type="Full-time"),
        dict(company=1, title="Business Intelligence Analyst",
             description="Create dashboards and reports to support business decision-making.",
             required_skills=["power bi", "tableau", "sql", "data visualization"], minimum_cgpa=7.5,
             minimum_tenth=75, minimum_twelfth=75, backlog_allowed=0,
             qualification="MCA / M.Sc in Data Science", experience_required="0-2 years",
             salary="7-9 LPA", location="Bengaluru", job_type="Full-time"),
        dict(company=2, title="Security Analyst",
             description="Monitor and respond to security incidents and vulnerabilities.",
             required_skills=["cybersecurity", "network security", "incident response"], minimum_cgpa=7.0,
             minimum_tenth=70, minimum_twelfth=70, backlog_allowed=1,
             qualification="MCA / B.Tech", experience_required="0-2 years",
             salary="8-10 LPA", location="Mumbai", job_type="Full-time"),
        dict(company=0, title="Technical Support Engineer",
             description="Provide technical support and troubleshooting for software products.",
             required_skills=["technical support", "troubleshooting", "customer service"], minimum_cgpa=6.0,
             minimum_tenth=60, minimum_twelfth=60, backlog_allowed=2,
             qualification="MCA / BCA", experience_required="0-1 years",
             salary="4-6 LPA", location="Pune", job_type="Full-time"),
        dict(company=1, title="AI Product Manager",
             description="Lead the development and launch of AI-powered products.",
             required_skills=["product management", "ai", "machine learning"], minimum_cgpa=8.0,
             minimum_tenth=80, minimum_twelfth=80, backlog_allowed=0,
             qualification="MCA / MBA", experience_required="2-4 years",
             salary="12-15 LPA", location="Bengaluru", job_type="Full-time"),
        dict(company=2, title="Blockchain Developer",
             description="Develop and maintain blockchain-based applications and smart contracts.",
             required_skills=["blockchain", "solidity", "ethereum"], minimum_cgpa=7.5,
             minimum_tenth=75, minimum_twelfth=75, backlog_allowed=0,
             qualification="MCA / B.Tech", experience_required="0-2 years",
             salary="9-12 LPA", location="Mumbai", job_type="Full-time"),
        dict(company=0, title="DevOps Intern",
             description="Assist in managing CI/CD pipelines and cloud infrastructure.",
             required_skills=["docker", "aws", "linux"], minimum_cgpa=7.0,
             minimum_tenth=70, minimum_twelfth=70, backlog_allowed=1,
             qualification="MCA / B.Tech", experience_required="0 years",
             salary="20,000/month", location="Pune", job_type="Internship"),
        dict(company=1, title="Data Science Intern",
             description="Support data science projects and model development.",
             required_skills=["python", "machine learning", "data analysis"], minimum_cgpa=7.5,
             minimum_tenth=70, minimum_twelfth=70, backlog_allowed=0,
             qualification="MCA / M.Sc in Data Science", experience_required="0 years",
             salary="25,000/month", location="Bengaluru", job_type="Internship"),
        dict(company=2, title="Frontend Intern",
             description="Assist in developing responsive user interfaces using React.js.",
             required_skills=["javascript", "react", "html", "css"], minimum_cgpa=6.5,
             minimum_tenth=65, minimum_twelfth=65, backlog_allowed=1,
             qualification="MCA / BCA", experience_required="0 years",
             salary="20,000/month", location="Mumbai", job_type="Internship"),
        dict(company=0, title="Software Engineer (C++)",
             description="Develop high-performance applications using C++ and STL.",
             required_skills=["c++", "data structures", "algorithms"], minimum_cgpa=7.0,
             minimum_tenth=70, minimum_twelfth=70, backlog_allowed=1,
             qualification="MCA / B.Tech", experience_required="0-1 years",
             salary="6-8 LPA", location="Pune", job_type="Full-time"),
        dict(company=1, title="Data Visualization Specialist",
             description="Create interactive visualizations and dashboards for data insights.",
             required_skills=["tableau", "power bi", "d3.js"], minimum_cgpa=7.5,
             minimum_tenth=75, minimum_twelfth=75, backlog_allowed=0,
             qualification="MCA / M.Sc in Data Science", experience_required="0-2 years",
             salary="7-9 LPA", location="Bengaluru", job_type="Full-time"),
        dict(company=2, title="Mobile App Intern (React Native)",
             description="Assist in developing cross-platform mobile applications using React Native.",
             required_skills=["react native", "javascript", "mobile development"], minimum_cgpa=7.0,
             minimum_tenth=70, minimum_twelfth=70, backlog_allowed=1,
             qualification="MCA / B.Tech", experience_required="0 years",
             salary="20,000/month", location="Mumbai", job_type="Internship"),
        dict(company=0, title="Cloud Infrastructure Engineer",
             description="Manage and optimize cloud infrastructure on AWS and Azure.",
             required_skills=["cloud computing", "aws", "azure", "devops"], minimum_cgpa=7.5,
             minimum_tenth=75, minimum_twelfth=75, backlog_allowed=0,
             qualification="MCA / B.Tech", experience_required="0-2 years",
             salary="9-11 LPA", location="Pune", job_type="Full-time"),
        dict(company=1, title="AI/ML Research Intern",
             description="Support research on AI and machine learning algorithms.",
             required_skills=["python", "machine learning", "deep learning"], minimum_cgpa=7.5,
             minimum_tenth=70, minimum_twelfth=70, backlog_allowed=0,
             qualification="MCA / M.Sc in Data Science", experience_required="0 years",
             salary="25,000/month", location="Bengaluru", job_type="Internship"),
        dict(company=2, title="Backend Developer (Node.js)",
             description="Develop and maintain backend services using Node.js and Express.",
             required_skills=["node.js", "express", "mongodb"], minimum_cgpa=7.0,
             minimum_tenth=70, minimum_twelfth=70, backlog_allowed=1,
             qualification="MCA / B.Tech", experience_required="0-1 years",
             salary="6-8 LPA", location="Mumbai", job_type="Full-time"),
        dict(company=0, title="UI/UX Intern",
             description="Assist in designing user interfaces and improving user experience.",
             required_skills=["ui design", "ux design", "figma"], minimum_cgpa=6.5,
             minimum_tenth=65, minimum_twelfth=65, backlog_allowed=1,
             qualification="MCA / B.Des", experience_required="0 years",
             salary="20,000/month", location="Pune", job_type="Internship"),  
        dict(company=1, title="Data Engineer Intern",
             description="Assist in building and maintaining data pipelines and ETL processes.",
             required_skills=["python", "sql", "etl"], minimum_cgpa=7.5,
             minimum_tenth=70, minimum_twelfth=70, backlog_allowed=0,
             qualification="MCA / M.Sc in Data Science", experience_required="0 years",
             salary="25,000/month", location="Bengaluru", job_type="Internship"),  
        dict(company=2, title="Cybersecurity Intern",
             description="Assist in monitoring and responding to security incidents and vulnerabilities.",
             required_skills=["cybersecurity", "network security", "incident response"], minimum_cgpa=7.0,
             minimum_tenth=70, minimum_twelfth=70, backlog_allowed=1,
             qualification="MCA / B.Tech", experience_required="0 years",
             salary="20,000/month", location="Mumbai", job_type="Internship"),
        dict(company=0, title="Software Quality Assurance Intern",
             description="Assist in designing and executing test plans to ensure product quality.",
             required_skills=["testing", "unit testing", "sql"], minimum_cgpa=6.0,
             minimum_tenth=60, minimum_twelfth=60, backlog_allowed=2,
             qualification="MCA / BCA", experience_required="0 years",
             salary="20,000/month", location="Pune", job_type="Internship"),
        dict(company=1, title="Business Analyst Intern",
             description="Assist in analyzing business processes and providing insights for improvement.",
             required_skills=["business analysis", "data analysis", "excel"], minimum_cgpa=7.0,
             minimum_tenth=70, minimum_twelfth=70, backlog_allowed=1,
             qualification="MCA / MBA", experience_required="0 years",
             salary="20,000/month", location="Bengaluru", job_type="Internship"),
        dict(company=2, title="Cloud Solutions Intern",
             description="Assist in designing and implementing cloud-based solutions on AWS and Azure.",
             required_skills=["cloud computing", "aws", "azure"], minimum_cgpa=7.5,
             minimum_tenth=75, minimum_twelfth=75, backlog_allowed=0,
             qualification="MCA / B.Tech", experience_required="0 years",
             salary="25,000/month", location="Mumbai", job_type="Internship"),
        dict(company=0, title="Technical Writer Intern",
             description="Assist in creating technical documentation and user guides for software products.",
             required_skills=["technical writing", "documentation", "communication"], minimum_cgpa=6.0,
             minimum_tenth=60, minimum_twelfth=60, backlog_allowed=2,
             qualification="MCA / BCA", experience_required="0 years",
             salary="20,000/month", location="Pune", job_type="Internship"),
        dict(company=1, title="AI Ethics Intern",
             description="Assist in researching and implementing ethical AI practices and guidelines.",
             required_skills=["ai ethics", "research", "python"], minimum_cgpa=7.5,
             minimum_tenth=70, minimum_twelfth=70, backlog_allowed=0,
             qualification="MCA / M.Sc in Data Science", experience_required="0 years",
             salary="25,000/month", location="Bengaluru", job_type="Internship"),
        dict(company=2, title="Blockchain Intern",
             description="Assist in developing and maintaining blockchain-based applications and smart contracts.",
             required_skills=["blockchain", "solidity", "ethereum"], minimum_cgpa=7.0,
             minimum_tenth=70, minimum_twelfth=70, backlog_allowed=1,
             qualification="MCA / B.Tech", experience_required="0 years",
             salary="20,000/month", location="Mumbai", job_type="Internship"),
          
    ]

    job_ids = []
    for jdata in jobs_data:
        company_uid, company_id, cdata = company_ids[jdata["company"]]
        jid = jobs_col.insert_one({
            "company_id": company_id, "title": jdata["title"], "description": jdata["description"],
            "required_skills": jdata["required_skills"], "minimum_cgpa": jdata["minimum_cgpa"],
            "minimum_tenth": jdata["minimum_tenth"], "minimum_twelfth": jdata["minimum_twelfth"],
            "backlog_allowed": jdata["backlog_allowed"], "eligible_departments": [],
            "qualification": jdata["qualification"], "experience_required": jdata["experience_required"],
            "salary": jdata["salary"], "location": jdata["location"], "job_type": jdata["job_type"],
            "deadline": deadline, "status": "open", "created_at": now(),
        }).inserted_id
        job_ids.append(jid)
    print(f"Created {len(job_ids)} jobs.")

    # ---- Applications ----
    # Aarav applies to job 0 (Python Full Stack) and gets shortlisted
    # Diya applies to job 5 (Java Backend) and gets selected -> placement
    # Rohan applies to job 1 (Frontend)
    # Ishita applies to job 2 (Data Analyst) and job 3 (ML Engineer)
    app_specs = [
        (0, 0, "Shortlisted"), (1, 5, "Selected"), (2, 1, "Applied"),
        (3, 2, "Shortlisted"), (3, 3, "Under Review"),
    ]
    application_ids = []
    for s_idx, j_idx, status in app_specs:
        _, sid, _ = student_ids[s_idx]
        jid = job_ids[j_idx]
        aid = applications_col.insert_one({
            "student_id": sid, "job_id": jid, "resume_id": None,
            "eligibility_status": "Eligible", "eligibility_reason": "Eligible",
            "application_date": now(), "status": status,
            "created_at": now(), "updated_at": now(),
        }).inserted_id
        application_ids.append((aid, s_idx, j_idx, status))
    print(f"Created {len(application_ids)} applications.")

    # ---- Interviews ----
    interview_date = (now() + timedelta(days=7)).strftime("%Y-%m-%d")
    for aid, s_idx, j_idx, status in application_ids:
        if status in ("Shortlisted", "Selected"):
            _, sid, _ = student_ids[s_idx]
            jid = job_ids[j_idx]
            interviews_col.insert_one({
                "student_id": sid, "job_id": jid, "application_id": aid,
                "date": interview_date, "time": "10:00 AM", "mode": "Online", "round": "Round 1",
                "location_or_link": "https://meet.example.com/interview",
                "status": "Completed" if status == "Selected" else "Scheduled",
                "result": "Passed" if status == "Selected" else None,
                "feedback": "Strong technical performance." if status == "Selected" else "",
                "created_at": now(), "updated_at": now(),
            })
    print("Created sample interviews.")

    # ---- Placements ----
    diya_uid, diya_sid, _ = student_ids[1]
    finedge_uid, finedge_cid, _ = company_ids[2]
    java_job_id = job_ids[5]
    placements_col.insert_one({
        "student_id": diya_sid, "company_id": finedge_cid, "job_id": java_job_id,
        "package": "8.5 LPA", "joining_date": (now() + timedelta(days=60)).strftime("%Y-%m-%d"),
        "placement_year": "2026", "status": "Confirmed", "created_at": now(),
    })
    print("Created 1 sample placement (Diya Patel @ FinEdge Systems).")

    # ---- Notifications ----
    for uid, sid, sdata in student_ids[:3]:
        notifications_col.insert_one({
            "user_id": uid, "title": "Welcome to the Placement Portal",
            "message": "Complete your profile and upload your resume to get AI-powered job recommendations.",
            "category": "general", "is_read": False, "created_at": now(),
        })
    print("Created welcome notifications.")

    print("\nSeed complete!\n")
    print("Demo credentials:")
    print("  Admin:      admin@campus.edu / Admin@123")
    print("  Student:    aarav.sharma@student.edu / Student@123")
    print("  Recruiter:  hr@technova.com / Recruiter@123")


if __name__ == "__main__":
    init_indexes()
    seed()
