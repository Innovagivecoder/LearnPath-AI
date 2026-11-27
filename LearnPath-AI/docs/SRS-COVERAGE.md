# SRS traceability

Based on SRS v1.0, 9 September 2026. Status describes source implementation, not successful end-to-end acceptance testing.

| Requirements | Status / implementation |
|---|---|
| FR-001–005 | Register, login, password complexity, local logout, database-backed RBAC. Public registration restricted to learners; staff roles assigned by admin. |
| FR-006 | SMTP password reset with expiring hashed token; requires configuration. |
| FR-007–010 | Profile form, taxonomy skill selection, interests, role, domain, pace. Single page rather than multistep. |
| FR-011 | Partial: experience level user-selected; assessment proficiency and completed skill coverage updated separately. |
| FR-012–015 | Staff quiz creation, learner quizzes, server scoring, proficiency and target gaps. Timer is client-side. |
| FR-016–020 | Python receives profile-derived skills, gaps and history; cosine scoring, top 10, prerequisite labels. |
| FR-021–024 | Ordered paths, prerequisite resolution, timeline and alternatives by overlapping skills. Alternatives are suggestions, not path substitutions. |
| FR-025–027 | Search, category/level/skill/duration filters, side-by-side comparison table. |
| FR-028–031 | Progress records and results history; UI refresh after completion. FR-029 partial: skill coverage rather than original path completion percentage. |
| FR-032–035 | Accept/reject/ignore, rating and text feedback, preference weights. Rating is accessible on details rather than prompted automatically. |
| FR-036–039 | User activation, role assignment/deletion, course CRUD, taxonomy add/delete, recent errors and login failures. Taxonomy rename not implemented; no admin pagination or bulk actions. |
| FR-040–043 | Learner metrics/gaps and admin dashboard, CSV engagement export. No comprehensive activity export. |
| BR-001 | Prerequisite checking in path and progress endpoints; intermediate steps can be planned before actual completion. |
| BR-002 | Gaps recalculated on recommendation requests (including profile changes), not exclusively on quiz/completion. |
| BR-003 | Editing blocked during active enrollment, version counter incremented; no historical version snapshots. |
| NFR-005,009,016 | bcrypt 12 rounds, JWT and RBAC, separate frontend/backend/AI. |
| NFR-006 | Fixed 24h JWT rather than inactivity-based expiry; no token revocation on logout/reset. |
| NFR-008,010,013,014,018,019,021 | Basic allowlisted inputs, React escaping, friendly errors, responsive styling, simple navigation, API docs/Postman, MongoDB error logs, independent AI service. Partial; security/accessibility testing not performed. |
| NFR-001–004,007,011–012,015,017,020,022–023 | Not verified or deployment work: latency, concurrency, TLS, multi-document atomicity, backups, accessibility, lint enforcement, horizontal scaling, uptime and maintenance notifications. |

Database design uses embedded profile, skills and prerequisites instead of all separate junction collections. Current path is stored per learner and replaced on refresh. This is an intentional MongoDB simplification. The SRS external catalog/cloud provider TBDs remain open.
