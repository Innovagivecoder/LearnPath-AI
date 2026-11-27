# LearnPath AI

AI-Powered Personalized Course & Learning Path Recommendation Portal

Academic project | KIET Group of Institutions | Om Prakash Yadav

A MERN application with a separate Python recommendation service. Learners identify skill gaps, take quizzes, discover courses and follow prerequisite-aware career roadmaps. Administrators manage users, taxonomy, reports and content; course managers curate content and assessments.

## Architecture

```mermaid
flowchart LR
  A[React / Vite] -->|REST + JWT| B[Express / Node.js]
  B -->|Mongoose| C[(MongoDB)]
  B -->|JSON REST| D[Python FastAPI recommender]
```

## Prerequisites

- VS Code, Git, Node.js 22 LTS (18+ may work, Vite 6 requires a supported Node version), Python 3.10–3.12 recommended, MongoDB Community Server 5+ or Atlas.
- Windows PowerShell instructions below. If PowerShell blocks npm scripts, use `npm.cmd` as shown. No paid API key is needed.

## Run locally in VS Code (Windows)

1. Extract the ZIP, open the **LearnPath-AI** directory in VS Code (File > Open Folder).
2. Start MongoDB. If installed as a Windows service, check `Get-Service MongoDB`; in an elevated terminal use `Start-Service MongoDB` if stopped. Alternatively use Atlas and put its connection URI in `backend/.env`.
3. Open three VS Code terminals using Terminal > New Terminal. Run these commands from the project root in each.

**Terminal 1 — Python AI service**

```powershell
cd ai-engine
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn main:app --port 8000
```

If `py` is unavailable, use `python -m venv .venv` instead. Health: http://127.0.0.1:8000/health ; Swagger: http://127.0.0.1:8000/docs

**Terminal 2 — Backend**

```powershell
cd backend
Copy-Item .env.example .env
npm.cmd install
```

Open `backend/.env`, set `JWT_SECRET` to a unique random secret at least 32 characters, and change demo staff passwords if exposing this application. You can generate a random secret using:

```powershell
node -e "console.log(require('crypto').randomBytes(48).toString('hex'))"
```

Paste the generated value into `.env`. Then:

```powershell
npm.cmd run seed
npm.cmd run dev
```

Health: http://localhost:5000/api/health . Seed is idempotent and does not overwrite existing staff passwords. It creates 14 example courses, 3 quizzes, taxonomy and two staff accounts. Sample course links are public learning resources, not an integrated course provider catalog.

**Terminal 3 — Frontend**

```powershell
cd frontend
Copy-Item .env.example .env
npm.cmd install
npm.cmd run dev
```

Open http://localhost:5173 . Keep all three terminals running. If a port is occupied, update both its service and any corresponding URL in the environment files. For Linux/macOS, use `python3 -m venv .venv`, `.venv/bin/python`, `cp` and `npm` instead of the Windows equivalents.

## Demo accounts and workflow

Register a learner with any unused email and strong password, e.g. `Student@12345`. Public signup creates learner accounts only, to avoid privilege escalation. Default local staff accounts (from `.env.example`):

| Role | Email | Password |
|---|---|---|
| Admin | admin@learnpath.local | Admin@12345 |
| Course manager | manager@learnpath.local | Manager@12345 |

These are deliberately public demo credentials. Never use them in production. Change the seed values before the first seed for any shared deployment.

Learner: register → My profile → choose Full Stack Developer and select existing skills → save → Overview / Learning path → start prerequisites → mark completed → review refreshed recommendations. Take an assessment and give feedback to change recommendations. Explore courses supports filters and comparison. The application tracks self-reported learning, not verified certification.

Admin: sign in → Manage courses → add/edit/delete courses → Manage quizzes → create quiz → Manage users → activate/deactivate or assign roles → Taxonomy → Admin dashboard → export CSV. Manager can manage courses and quizzes only.

## AI methodology

The Python service calculates binary-vector cosine similarity over course skills and the learner's target skill gaps. The score uses 65% gap similarity, 25% target similarity, a 10% interest match bonus and bounded skill preference adjustments derived from accepted/rejected recommendations. Scores are clipped to [0,1]; they are relevance scores, not calibrated probabilities. A recursive prerequisite resolver orders courses, avoids cycles and reports missing catalog coverage. Completed courses and assessment proficiency (70% threshold) affect recommendations. No trained neural model, external LLM or paid service is claimed. The algorithm weights are implementation choices for SRS TBD-01.

## Project structure

```text
LearnPath-AI/
  frontend/       React UI, Vite configuration and styling
  backend/        Express routes, Mongoose models, catalog and seed
  ai-engine/      FastAPI service and recommendation tests
  docs/           API reference, SRS traceability and manual tests
  .vscode/        Extension recommendations
  .gitignore      Excludes credentials and dependencies
  README.md       This guide
```

## API and testing

See [API reference](docs/API.md), [Postman collection](docs/LearnPath.postman_collection.json), [manual test plan](docs/TESTING.md), and [SRS coverage](docs/SRS-COVERAGE.md). For Python tests, from `ai-engine` with dependencies installed:

```powershell
.\.venv\Scripts\python.exe -m unittest -v
```

Frontend production build: `cd frontend` then `npm.cmd run build`. Backend syntax check: `cd backend` then `node --check server.js`. To test API in Thunder Client, login, copy token, select Bearer authentication, and call `/api/me` or `/api/recommendations`.

## Forgot password

Configure SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASS, SMTP_FROM and CLIENT_URL in backend/.env to send reset links. Without SMTP this feature returns a clear configuration error. Never commit email credentials.

## Push to GitHub

Create a new **empty** repository called `learnpath-ai` at https://github.com/new (do not initialize it with another README). From the project root:

```powershell
git init
git add .
git status
git commit -m "Initial commit: LearnPath AI portal"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/learnpath-ai.git
git push -u origin main
```

Replace YOUR_USERNAME with your actual GitHub username. If Git asks for identity, use `git config user.name "Your Name"` and `git config user.email "your-email"`. Authenticate using the browser/Git Credential Manager. Check that `.env` is not staged before committing. Keep private if institutional rules require it.

## Deployment and limitations

This is a local academic implementation, not a production-certified system. Deploy the Vite build to a static host, Express and FastAPI as separate services, and MongoDB to a managed cluster; configure URLs, CORS, HTTPS, secrets and backups. The SRS latency, 500-user concurrency, WCAG compliance, uptime, backup recovery and full ACID guarantees have not been independently verified. JWT expires 24 hours after issue rather than rolling inactivity. Quiz timer is client-side. Skill coverage is used for progress, not a frozen original-path course percentage. See SRS coverage for other partial items. No third-party course catalog integration is enabled.
