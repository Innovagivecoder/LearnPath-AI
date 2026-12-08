from fastapi import FastAPI
from pydantic import BaseModel, Field
from math import sqrt
app = FastAPI(title="LearnPath recommendation engine")
class Input(BaseModel):
    courses: list[dict]
    known: list[str] = Field(default_factory=list)
    target: list[str] = Field(default_factory=list)
    interests: list[str] = Field(default_factory=list)
    completed: list[str] = Field(default_factory=list)
    feedback: list[dict] = Field(default_factory=list)

def cosine(a, b):
    return len(a & b) / sqrt(len(a) * len(b)) if a and b else 0

def rank(data):
    known, target = set(data.known), set(data.target)
    gaps = target - known
    feedback = {str(f.get('course')): f for f in data.feedback}
    interest = {s.lower() for s in data.interests}
    weights = {}
    for c in data.courses:
        f = feedback.get(str(c['_id']), {})
        delta = {'Accepted': .08, 'Rejected': -.15}.get(f.get('interaction'), 0)
        for s in c.get('skills', []):
            weights[s] = max(-.25, min(.25, weights.get(s, 0) + delta))
    ranked = []
    for c in data.courses:
        skills = set(c.get('skills', []))
        if str(c['_id']) in data.completed or not skills - known:
            continue
        score = .65 * cosine(skills, gaps) + .25 * cosine(skills, target)
        if c.get('category', '').lower() in interest or interest & {s.lower() for s in skills}:
            score += .10
        score += sum(weights.get(s, 0) for s in skills) / max(1, len(skills))
        missing = sorted(set(c.get('prerequisites', [])) - known)
        ranked.append({**c, 'score': round(max(0, min(1, score)), 3), 'missing': missing, 'reason': 'Build ' + ', '.join(sorted(skills & gaps or skills - known))})
    ranked.sort(key=lambda c: (-c['score'], c.get('duration', 0), c['title']))
    # Include prerequisite providers even when not directly part of the target role.
    simulated = set(known)
    path = []
    visiting = set()
    def add(c):
        cid = str(c['_id'])
        if cid in visiting:
            return False
        if set(c['skills']) <= simulated:
            return True
        visiting.add(cid)
        for skill in c.get('prerequisites', []):
            if skill not in simulated:
                providers = [x for x in ranked if skill in x['skills'] and str(x['_id']) not in visiting]
                if not any(add(x) for x in providers):
                    visiting.remove(cid)
                    return False
        if cid not in {str(x['_id']) for x in path}:
            path.append(c)
            simulated.update(c['skills'])
        visiting.remove(cid)
        return True
    for c in ranked:
        if set(c['skills']) & (target - simulated):
            add(c)
    return {'gaps': sorted(gaps), 'known': sorted(known), 'recommendations': [c for c in ranked if c['score'] > 0][:10], 'path': path, 'uncovered': sorted(target - simulated)}
@app.get('/health')
def health():
    return {'status': 'ok'}
@app.post('/recommend')
def recommend(data: Input):
    return rank(data)


# ---------------- Career discovery (SRS 4.2) ----------------
class DiscoverInput(BaseModel):
    careers: list[dict]
    known: list[str] = Field(default_factory=list)
    interests: list[str] = Field(default_factory=list)
    answers: list[list[str]] = Field(default_factory=list)  # tag list per answered question
    branch: str = ''

DISCOVER_WEIGHTS = {'skills': .40, 'interests': .30, 'quiz': .30}

def discover(data):
    """Rank careers. Branch is NOT a scoring input (no branch -> career assumption);
    it is only used to flag cross-branch suggestions."""
    known = {s.lower() for s in data.known}
    interests = {s.lower() for s in data.interests}
    answers = [{t.lower() for t in a} for a in data.answers]
    active = {k: w for k, w in DISCOVER_WEIGHTS.items()
              if (k == 'skills' and known) or (k == 'interests' and interests) or (k == 'quiz' and answers)}
    total = sum(active.values())
    out = []
    for c in data.careers:
        req = {s.lower() for s in c.get('skills', [])}
        tags = {t.lower() for t in c.get('tags', [])}
        parts = {
            'skills': len(known & req) / len(req) if req else 0,
            'interests': min(1, len(interests & (tags | req)) / 2),
            'quiz': sum(1 for a in answers if a & tags) / len(answers) if answers else 0,
        }
        score = sum(parts[k] * w for k, w in active.items()) / total if total else 0
        have = [s for s in c.get('skills', []) if s.lower() in known]
        reasons = []
        if have: reasons.append('you already know ' + ', '.join(have))
        if parts['quiz'] >= .5: reasons.append('your questionnaire answers fit this field')
        if parts['interests'] > 0: reasons.append('it matches your interests')
        branches = {b.lower() for b in c.get('branches', [])}
        cross = bool(data.branch) and bool(branches) and data.branch.lower() not in branches
        out.append({
            'name': c['name'], 'domain': c.get('domain', ''), 'description': c.get('description', ''),
            'score': round(score, 3), 'crossBranch': cross,
            'skills': c.get('skills', []), 'missing': [s for s in c.get('skills', []) if s.lower() not in known],
            'reason': ('Good fit because ' + '; '.join(reasons)) if reasons else 'Answer the questionnaire or add skills/interests for a better match',
        })
    out.sort(key=lambda x: (-x['score'], x['name']))
    return {'careers': out}

@app.post('/discover')
def discover_endpoint(data: DiscoverInput):
    return discover(data)
