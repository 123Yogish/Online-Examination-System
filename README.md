# 🎓 ExamPulse - Online Examination System

A comprehensive, production-ready Full-Stack Online Examination Web Application built with the **MERN Stack** (MongoDB, Express.js, React.js, Node.js) and styled with modern Tailwind CSS.

---

## 🌟 Highlights & Key Features

### 1. 🔐 Role-Based Authentication & Authorization (JWT)
- **Two Core Roles**:
  - **Student (Examinee)**: Browse catalog, take timed examinations, receive instantaneous scoring, track exam history, and inspect question solutions.
  - **Teacher / Faculty (Examiner)**: Create, edit, and delete exams with rich MCQ questions; monitor student submissions; view aggregated cohort statistics (pass rate, class averages, grade distributions).
- **1-Click Demo Evaluation**: Instant login buttons for immediate testing as either Teacher or Student without manual sign-up.

### 2. ⏱️ Live Examination Environment
- **Real-Time Countdown Timer**: Synchronized with server start time with auto-submission when time runs out.
- **Interactive Question Palette**: Color-coded question navigation matrix (Answered, Unanswered, Marked for Review, Current Question).
- **Anti-Cheating Monitoring**: Automatic detection and logging of tab/window switches to preserve exam integrity.
- **Dynamic Question Types**: Supports multiple-choice options, custom marks per question, and code snippets.
- **Optional Negative Marking**: Configurable penalty per wrong answer.

### 3. 📊 Instant Automated Grading & Solution Reviews
- **Zero-Latency Evaluation**: Scores, percentages, and pass/fail statuses computed instantaneously upon submission.
- **In-Depth Answer Keys**: Question-by-question breakdown comparing candidate choices against correct answers, accompanied by explanatory notes.

### 4. 🔍 Search, Filtering & Sorting
- Real-time search across titles, descriptions, and topics.
- Subject/category filtering with live badge counts (Web Development, Computer Science, Frontend, Databases).
- Sorting by newest, shortest time, longest time, or alphabetical title.

### 5. 📈 Dashboards & Analytics
- **Teacher Dashboard**: Active exams count, question bank volume, total candidate submissions, cohort pass rate, and average scores.
- **Student Dashboard**: Completed assessments, pass percentage, average performance, top score, and recommended tests.

---

## 🛠️ Technology Stack

| Layer | Technologies |
| :--- | :--- |
| **Frontend** | React 18, Vite, Tailwind CSS, Lucide Icons, Plus Jakarta Sans font |
| **Backend** | Node.js, Express.js (ES Modules), RESTful API Architecture |
| **Database** | MongoDB, Mongoose ODM |
| **Authentication**| JSON Web Tokens (JWT), Bcrypt.js password hashing |
| **Testing** | Automated Integration Test Suite (`server/src/tests/api.test.js`) |
| **Version Control**| Git & GitHub |

---

## 🚀 Quick Start Guide

### Prerequisites
- **Node.js** (v18 or higher recommended)
- **MongoDB** running locally on port `27017` or a MongoDB Atlas URI

### 1. Clone & Install Dependencies
```bash
# Clone the repository
git clone <repository-url>
cd "Online Examination System"

# Install both backend and frontend dependencies
npm run install:all
```

*(Alternatively, run `npm install` inside both `server/` and `client/` directories).*

### 2. Seed the Database
Populate the database with realistic sample exams, questions, and test users:
```bash
npm run seed
```

### 3. Run Automated API Tests
Verify all 12 core test suites (Auth, CRUD, Live Attempt, Instant Scoring, Dashboards):
```bash
npm test
```

### 4. Start the Application

#### Option A: Development Mode (Hot Reloading)
Open two terminal windows:
```bash
# Terminal 1: Backend Server (Port 5000)
npm run dev:server

# Terminal 2: Vite React Frontend (Port 3000)
npm run dev:client
```
Visit **http://localhost:3000** in your web browser.

#### Option B: Production Server (Single Port Serving Full Stack)
```bash
# Build the React frontend
npm run build:client

# Start the Node.js server
npm run dev:server
```
Visit **http://localhost:5000** in your web browser.

---

## 👥 Pre-Configured Test Accounts

| Role | Email | Password | Features |
| :--- | :--- | :--- | :--- |
| **Teacher (Examiner)** | `teacher@exam.com` | `teacher123` | Create exams, add questions, view submissions, analytics |
| **Student (Examinee)** | `student@exam.com` | `student123` | Take live exams, instant score review, performance history |
| **Student 2** | `john@exam.com` | `student123` | Additional candidate records in cohort analytics |

*(You can also register a new account anytime with the role of your choice, or click the **1-Click Demo Evaluation** buttons on the login page).*

---

## 📡 API Reference Overview

### Authentication (`/api/auth`)
- `POST /api/auth/register` - Create student or teacher account
- `POST /api/auth/login` - Authenticate user & issue JWT
- `GET /api/auth/me` - Retrieve current user profile

### Examinations (`/api/exams`)
- `GET /api/exams` - Search, filter, and paginate exams
- `GET /api/exams/categories` - Distinct categories and exam counts
- `GET /api/exams/:id` - Fetch single exam (questions masked during test taking)
- `POST /api/exams` - Create new exam with question bank *(Teacher/Admin)*
- `PUT /api/exams/:id` - Update exam metadata & questions *(Teacher/Admin)*
- `DELETE /api/exams/:id` - Delete exam and cascade delete its attempts *(Teacher/Admin)*

### Attempts & Scoring (`/api/attempts`)
- `POST /api/attempts/start/:examId` - Initialize or resume exam session with timer
- `POST /api/attempts/submit/:attemptId` - Grade answers, check negative marking, compute percentage
- `GET /api/attempts/my-history` - Retrieve student's attempt history
- `GET /api/attempts/:id` - Detailed review with correct answers & explanations
- `GET /api/attempts/exam/:examId` - Teacher review of all candidate submissions

### Analytics (`/api/analytics`)
- `GET /api/analytics/dashboard` - Role-aware metrics and recent activity

---

## 📦 Project Structure

```
Online Examination System/
├── client/                     # Frontend Application (React + Vite + Tailwind)
│   ├── src/
│   │   ├── components/         # Navbar, StatsCard, ExamCard, SearchFilterBar
│   │   ├── context/            # AuthContext (JWT management & demo switcher)
│   │   ├── pages/
│   │   │   ├── AuthPage.jsx            # Sign in / Register / 1-Click Demo
│   │   │   ├── StudentDashboard.jsx    # Student KPI stats & available exams
│   │   │   ├── TeacherDashboard.jsx    # Examiner KPI metrics & exam management
│   │   │   ├── ExamBrowsePage.jsx      # Filterable catalogue of assessments
│   │   │   ├── LiveExamPage.jsx        # Countdown timer, palette & anti-cheat
│   │   │   ├── ExamReviewPage.jsx      # Detailed score breakdown & explanations
│   │   │   ├── ExamEditorPage.jsx      # Dynamic question builder (CRUD)
│   │   │   ├── ExamSubmissionsPage.jsx # Examiner view of student submissions
│   │   │   └── StudentHistoryPage.jsx  # Student past attempts log
│   │   ├── services/api.js     # Centralized fetch wrapper with JWT injection
│   │   ├── App.jsx             # Root layout & view controller
│   │   └── main.jsx            # React root mount
│   ├── tailwind.config.js      # Custom theme colors and typography
│   └── vite.config.js          # Vite config with API proxy
│
├── server/                     # Backend Application (Node.js + Express + Mongoose)
│   ├── src/
│   │   ├── config/db.js        # MongoDB connection setup
│   │   ├── controllers/        # Auth, Exam, Attempt, and Analytics handlers
│   │   ├── middleware/auth.js  # JWT validation & role-based route guard
│   │   ├── models/             # User, Exam (with Question schema), Attempt
│   │   ├── routes/             # Express modular routes
│   │   ├── seeds/seed.js       # Database seeder with realistic exams
│   │   ├── tests/api.test.js   # Automated integration test suite
│   │   └── server.js           # Express app bootstrap & static serving
│   ├── .env.example            # Environment variables template
│   └── package.json            # Server dependencies & scripts
│
├── .gitignore                  # Git ignore rules for node_modules, build & env
├── package.json                # Root orchestration scripts
└── README.md                   # Comprehensive system documentation
```

---

## 🐙 Version Control & GitHub Instructions

To connect and push this repository to GitHub:

```bash
# 1. Stage and commit files locally
git add .
git commit -m "feat: initial commit of complete Online Examination System"

# 2. Add your GitHub remote repository
git remote add origin https://github.com/<your-username>/<your-repo-name>.git

# 3. Rename branch to main (if preferred) and push
git branch -M main
git push -u origin main
```
