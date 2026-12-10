SKILLS = {
    'diagnose': {'status', 'events', 'metrics'},
    'explain': {'search_docs'},
}
def available(skill, allowed):
    return sorted(SKILLS.get(skill, set()) & allowed)
assert available('diagnose', {'status','search_docs'}) == ['status']
assert available('unknown', {'status'}) == []
