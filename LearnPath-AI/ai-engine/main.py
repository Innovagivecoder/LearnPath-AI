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
