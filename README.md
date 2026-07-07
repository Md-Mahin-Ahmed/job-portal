# 🧑‍💼 Django Job Portal

A full-featured Job Portal web application built with **Django** as part of the **NSDA Level-4 Web Application Development with Python** project.

## 📌 Project Overview

The Job Portal connects **Recruiters** and **Job Seekers** on a single platform.

- Recruiters can register, manage their company profile, and post multiple job openings.
- Job Seekers can register, create their profile, upload resumes, search for jobs, and apply for multiple positions.
- The system also provides skill-based job matching to help users find relevant opportunities.

---

## 🚀 Features

### 🔐 Authentication
- User Registration
- User Login
- Secure Logout
- Password Validation

### 👤 User Roles
- Recruiter
- Job Seeker

### 🏢 Recruiter Features
- Create and update company profile
- Post multiple job vacancies
- View posted jobs
- Manage job listings
- View applicants
- Skill-based dashboard

### 👨‍💻 Job Seeker Features
- Create and update profile
- Upload resume
- Add skills
- Search jobs
- Apply for jobs
- View applied jobs
- Skill matching dashboard

### 💼 Job Management
- Create Job Posts
- Job Categories
- Number of Openings
- Job Description
- Required Skills

### 🔍 Search & Matching
- Search jobs by keyword
- Skill-based job matching
- Dashboard showing matched jobs

---

## 🛠️ Technologies Used

- Python 3
- Django
- HTML5
- CSS3
- Bootstrap
- JavaScript
- SQLite3
- Django ORM

---

## 📂 Project Structure

```
JobPortal/
│
├── accounts/
├── recruiters/
├── jobseekers/
├── jobs/
├── templates/
├── static/
├── media/
├── db.sqlite3
├── manage.py
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/job-portal.git
```

### 2. Go to Project Folder

```bash
cd job-portal
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux/macOS**

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply Migrations

```bash
python manage.py migrate
```

### 7. Create Superuser

```bash
python manage.py createsuperuser
```

### 8. Run Development Server

```bash
python manage.py runserver
```

Open your browser and visit:

```
http://127.0.0.1:8000/
```

---

## 🗄️ Database

- SQLite3
- Django ORM

---

## 📸 Main Modules

- Home Page
- Registration
- Login
- Recruiter Dashboard
- Job Seeker Dashboard
- Profile Management
- Job Posting
- Job Search
- Apply for Job
- Skill Matching Dashboard

---

## 🎯 Learning Outcomes

Through this project, I learned:

- Django Project Structure
- Django Models
- Django Views
- Django Templates
- URL Routing
- Authentication & Authorization
- CRUD Operations
- File Upload (Resume)
- Database Design
- Form Handling
- User Role Management

---

## 📋 Project Requirements Covered

- ✅ User Registration
- ✅ User Login
- ✅ Recruiter Profile
- ✅ Job Seeker Profile
- ✅ Resume Upload
- ✅ Job Posting
- ✅ Job Search
- ✅ Apply for Job
- ✅ Skill Matching
- ✅ Database Integration

---

## 👨‍💻 Author

**Md Mahin**

- Diploma in Computer Science
- Django Developer
- Certified Web Designer

---

## 📄 License

This project was developed for educational purposes as part of the **NSDA Level-4 Web Application Development with Python** course.
