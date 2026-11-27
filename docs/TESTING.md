# Manual acceptance test checklist

Run all services and seed data first. These are expected outcomes, not claims of execution.

| Test | Expected |
|---|---|
| Register weak password | HTTP 400 |
| Register strong password | Account created, learner role |
| Login incorrect password | HTTP 401 |
| Learner calls /admin/users | HTTP 403 |
| Profile Full Stack Developer, no skills | Skill gaps include HTML, JS, React etc. |
| Generate path | Web basics and JS before React; JS before Node |
| Mark React started without prerequisites | HTTP 409 |
| Complete web foundations and JS | React becomes eligible |
| Submit JavaScript answers [1,0,2] | Score 100% |
| Reject a recommended course | Subsequent relevant skill scores decrease |
| Search MongoDB, filter Beginner | Matching catalog item |
| Compare two courses | Side-by-side skills/prerequisites |
| Admin creates course | New course appears in catalog |
| Manager edits active enrollment | HTTP 409 |
| Admin deactivates learner | Learner's next authenticated request fails |
| Admin exports | CSV downloads |
| Stop Python, refresh recommendation | Friendly unavailable message |
| Mobile width 320px | Navigation and forms remain usable (verify manually) |

Suggested screenshots: login, register, profile, assessment, recommendation dashboard, path, catalog comparison, progress, admin dashboard, course form, users, MongoDB collections and Thunder Client login/GET/POST/PUT/DELETE.
