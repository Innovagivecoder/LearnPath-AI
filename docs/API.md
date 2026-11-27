# REST API reference

Base: `http://localhost:5000/api`. Except health and auth routes, send `Authorization: Bearer TOKEN`. JSON request bodies use `Content-Type: application/json`.

| Method | Route | Body / purpose | Access |
|---|---|---|---|
| GET | /health | Status | Public |
| POST | /auth/register | name,email,password | Public |
| POST | /auth/login | email,password | Public |
| POST | /auth/forgot | email | Public |
| POST | /auth/reset | code,password | Public |
| GET | /me | Current user | Signed in |
| PUT | /profile | degree,major,university,graduationYear,skills[],interests[],targetRole,pace,domain,level | Signed in |
| GET | /taxonomy | Roles and taxonomy | Signed in |
| GET | /courses | Course catalog | Signed in |
| POST | /courses | title,description,category,difficulty,duration,skills[],prerequisites[],syllabus[],url | Staff |
| PUT | /courses/:id | Same as create | Staff |
| DELETE | /courses/:id | Delete unused course | Staff |
| GET | /quizzes | Questions without answers | Signed in |
| POST | /quizzes | skill,title,questions[{text,options[],answer}] | Staff |
| POST | /quizzes/:id/submit | answers[] (zero-based integer indexes) | Signed in |
| GET | /results | Assessment history | Signed in |
| GET | /progress | Course history | Signed in |
| PUT | /progress/:id | status: In Progress or Completed | Signed in |
| PUT | /feedback/:id | interaction: Accepted/Rejected/Ignored, rating?, comment? | Signed in |
| GET | /recommendations | gaps, known, recommendations, path, uncovered | Signed in |
| GET | /admin/users | User list | Admin |
| PATCH | /admin/users/:id | active and/or role | Admin |
| DELETE | /admin/users/:id | Delete account and associated records | Admin |
| POST | /admin/taxonomy | type, name | Admin |
| DELETE | /admin/taxonomy/:id | Remove taxonomy | Admin |
| GET | /admin/report | Metrics and logs | Admin |
| GET | /admin/export | CSV progress records | Admin |

Python service: GET `/health`, POST `/recommend` with `{courses, known, target, interests, completed, feedback}`. Swagger at http://127.0.0.1:8000/docs. Keep this service private in production.
