<div align="center">

# 🎓 LearnPath AI

**Your skills. Your goals. Your learning journey.**

AI-powered personalized course and learning path recommendation portal

![React](https://img.shields.io/badge/React-Frontend-149ECA?logo=react&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-Backend-339933?logo=node.js&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-Database-47A248?logo=mongodb&logoColor=white)
![Python](https://img.shields.io/badge/Python-AI_Engine-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-Microservice-009688?logo=fastapi&logoColor=white)

[Features](#-key-features) · [Architecture](#-system-architecture) · [Quick start](#-installation-and-setup) · [AI engine](#-how-the-ai-recommendation-engine-works) · [Author](#-author)

</div>

---

LearnPath AI is a full-stack web application that helps students identify skill gaps, discover relevant courses, and generate personalized learning paths based on their skills, interests, educational background, and career goals.

The platform uses the MERN stack and a Python-based AI recommendation engine to provide personalized learning recommendations.

## ✨ Why LearnPath AI?

| Challenge | LearnPath AI approach |
|---|---|
| Too many courses to choose from | Rank courses by relevance to career goals |
| Unclear skill requirements | Identify missing skills through profile and assessments |
| No structured learning direction | Build prerequisite-aware learning paths |
| Difficulty tracking improvement | Track course completion and incorporate feedback |

## 🚀 Key Features

- Secure user registration and login using JWT
- Role-based access control
- Personalized learner dashboard
- Learner profile management
- AI-powered course recommendations
- Skill-gap analysis
- Personalized career roadmaps
- Skill assessment quizzes
- Course search, filtering and comparison
- Prerequisite-based learning paths
- Learning progress tracking
- Course ratings and feedback
- Administrator dashboard
- Course manager dashboard
- Course management using CRUD operations
- CSV report generation
- Responsive user interface

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| React.js | Frontend development |
| Vite | Frontend development server |
| CSS | UI design and responsiveness |
| Node.js | Backend runtime |
| Express.js | REST API development |
| MongoDB | Database |
| Mongoose | Database modeling |
| Python | AI recommendation engine |
| FastAPI | AI microservice |
| Cosine Similarity | Course recommendation algorithm |
| JWT | Authentication |
| bcrypt | Password hashing |
| Git & GitHub | Version control |
| Postman | API testing |

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[React Frontend] <-->|REST API| B[Node.js and Express Backend]
    B <-->|Mongoose| C[(MongoDB Database)]
    B <-->|HTTP API| D[Python FastAPI AI Engine]
    D --> E[Cosine Similarity]
    D --> F[Skill Gap Analysis]
    D --> G[Learning Path Generation]
```

## 📁 Project Structure

```text
LearnPath-AI/
│
├── frontend/
│   ├── src/
│   │   ├── main.jsx
│   │   └── style.css
│   ├── index.html
│   ├── package.json
│   └── .env.example
│
├── backend/
│   ├── server.js
│   ├── models.js
│   ├── catalog.js
│   ├── seed.js
│   ├── package.json
│   └── .env.example
│
├── ai-engine/
│   ├── main.py
│   ├── test_main.py
│   └── requirements.txt
│
├── docs/
│   ├── API.md
│   ├── TESTING.md
│   ├── SRS-COVERAGE.md
│   └── LearnPath.postman_collection.json
│
├── .vscode/
├── .gitignore
└── README.md
```

## ⚙️ Prerequisites

Before running the project, install:

- Node.js 22 recommended
- npm
- Python 3.10 or above
- MongoDB Community Server or MongoDB Atlas
- Visual Studio Code
- Git

Verify installation:

```powershell
node -v
npm.cmd -v
py --version
git --version
Get-Service MongoDB
```

## 💻 Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/Om-Prakash0/LearnPath-AI.git
cd LearnPath-AI
code .
```

Alternatively, download the ZIP file, extract it, and open the project folder in VS Code.

### Step 2: Start MongoDB

Check the MongoDB service:

```powershell
Get-Service MongoDB
```

If MongoDB is stopped, run PowerShell as administrator:

```powershell
Start-Service MongoDB
```

### Step 3: Start the AI Engine (Terminal 1)

```powershell
cd ai-engine
py -3 -m venv .venv
```

Install Python dependencies:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Start the AI microservice:

```powershell
.\.venv\Scripts\python.exe -m uvicorn main:app --port 8000
```

AI service documentation:

http://127.0.0.1:8000/docs

Health check:

http://127.0.0.1:8000/health

### Step 4: Start the Backend (Terminal 2)

Open a new terminal from the project root:

```powershell
cd backend
Copy-Item .env.example .env
npm.cmd install
```

Generate a secure JWT secret:

```powershell
node -e "console.log(require('crypto').randomBytes(48).toString('hex'))"
```

Open the backend `.env` file and replace the JWT_SECRET value with the generated secret.

Use the remaining configuration provided in `.env.example`.

Insert sample courses, assessments and staff accounts into MongoDB:

```powershell
npm.cmd run seed
```

Start the backend:

```powershell
npm.cmd run dev
```

Backend health check:

http://localhost:5000/api/health

### Step 5: Start the Frontend (Terminal 3)

Open another terminal from the project root:

```powershell
cd frontend
Copy-Item .env.example .env
npm.cmd install
npm.cmd run dev
```

### Step 6: Open the Application

Visit:

http://localhost:5173

Keep all three terminals running simultaneously.

## 🌐 Application URLs

| Service | URL |
|---|---|
| Frontend | http://localhost:5173 |
| Backend | http://localhost:5000 |
| Backend Health | http://localhost:5000/api/health |
| AI Engine | http://127.0.0.1:8000 |
| AI Health | http://127.0.0.1:8000/health |
| Swagger Documentation | http://127.0.0.1:8000/docs |

## 🔐 Demo Login Credentials

### Administrator

- Email: admin@learnpath.local
- Password: Admin@12345

### Course Manager

- Email: manager@learnpath.local
- Password: Manager@12345

### Student

Create a new account using the registration page.

These credentials are intended only for local demonstrations. Change them before deploying the application publicly.

## 🧠 How the AI Recommendation Engine Works

The recommendation engine uses content-based filtering, cosine similarity, prerequisite checking and feedback-based preference adjustments.

### Recommendation Workflow

1. Collect learner profile information.
2. Identify existing skills.
3. Identify the learner's target career.
4. Calculate missing skills.
5. Match missing skills with available courses.
6. Calculate course relevance scores.
7. Check course prerequisites.
8. Rank relevant courses.
9. Generate a personalized learning path.
10. Update recommendations using progress and feedback.

### Cosine Similarity

Cosine similarity measures the similarity between learner skill requirements and course skill vectors.

The recommendation scoring algorithm combines:

- 65% skill-gap similarity
- 25% target-skill similarity
- 10% interest-matching bonus
- Additional bounded feedback-based adjustments

The engine operates locally without requiring a paid AI API or external large language model.

## 🎯 Supported Career Paths

- Full Stack Developer
- Frontend Developer
- Backend Developer
- Data Scientist
- AI Engineer

## 👥 User Roles

| Feature | Learner | Course Manager | Admin |
|---|---|---|---|
| View courses | Yes | Yes | Yes |
| Personalized recommendations | Yes | — | — |
| Take assessments | Yes | — | — |
| Track learning progress | Yes | — | — |
| Provide feedback | Yes | — | — |
| Manage courses | No | Yes | Yes |
| Manage assessments | No | Yes | Yes |
| Manage users | No | No | Yes |
| Manage taxonomy | No | No | Yes |
| Generate administrative reports | No | No | Yes |

## 🗄️ Database

MongoDB is used to store application data, including:

- User accounts
- Learner profiles
- Skills and interests
- Course information
- Course prerequisites
- Assessments and results
- Learning progress
- Recommendation feedback

The database is accessed using Mongoose ODM.

## 🔌 API Documentation

The backend provides REST APIs for authentication, profiles, course management, assessments, recommendations, progress tracking, feedback and administration.

For complete API details, refer to:

- [API Documentation](docs/API.md)
- [Postman Collection](docs/LearnPath.postman_collection.json)
- [AI Engine Swagger Documentation](http://127.0.0.1:8000/docs)

## 🧪 Testing

### Python AI Engine Tests

From the ai-engine directory:

```powershell
.\.venv\Scripts\python.exe -m unittest -v
```

### Backend Syntax Testing

From the backend directory:

```powershell
node --check server.js
```

### Frontend Production Build

From the frontend directory:

```powershell
npm.cmd run build
```

Additional testing documentation is available in [TESTING.md](docs/TESTING.md).

## 🔒 Security Features

- JWT-based authentication
- bcrypt password hashing
- Role-based authorization
- Backend input validation
- Password complexity validation
- Protected REST API endpoints
- Environment variables for sensitive configuration
- Restricted public account registration

Never commit `.env` files, JWT secrets, database passwords or SMTP credentials to GitHub.

Password reset email functionality requires SMTP configuration.

## 📸 Project Screenshots

Screenshots of the following modules can be added after local testing:

- Login Page
- Registration Page
- Learner Dashboard
- AI Course Recommendations
- Personalized Learning Path
- Skill Assessment
- Progress Dashboard
- Administrator Dashboard
- Course Management

## 📋 Project Status

This project is an academic implementation based on the Software Requirements Specification.

Production-level performance, concurrency, uptime, accessibility compliance, automated backups and security certification have not been fully verified.

Refer to [SRS Coverage](docs/SRS-COVERAGE.md) for implementation details and limitations.

## 🔮 Future Enhancements

- Integration with external course providers
- Advanced machine learning recommendation models
- AI-powered learning assistant
- Collaborative filtering
- Automated certificate tracking
- Cloud deployment
- Advanced learner analytics
- Mobile application

## 👨‍💻 Author

**Om Prakash Yadav**

- B.Tech — Computer Science and Engineering
- KIET Group of Institutions
- Full Stack Development and Artificial Intelligence

## 🙏 Acknowledgements

- React.js
- Node.js
- Express.js
- MongoDB
- FastAPI
- Python
- KIET Group of Institutions

---

⭐ If you find this project useful, consider starring the repository.

**LearnPath AI — Learn Smarter, Build Skills, Achieve Your Career Goals.**
