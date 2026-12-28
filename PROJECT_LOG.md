# CodeNest Project Log

## Session 1 (2026-12-28): Phase 1 complete

### What we built
- Virtual environment, Django 5.2.19, requirements.txt (rebuild tested)
- Git repo with .gitignore, pushed to GitHub (branch: main)
- Django project "config" and app "learning"
- Views: home, about, topics. Named URL patterns for all three.
- Templates: base.html (with nav) extended by home, topics, about

### Decisions and why
- Project lives outside OneDrive to avoid sync conflicts with .venv and .git
- Project settings folder named "config"
- URLs given names (name="...") and linked with {% url %}, so changing an address does not break links
- Templates stored in learning/templates/learning/ so names cannot clash between apps
- Commit style: type: short summary (feat, fix, chore, docs, refactor, test)

### File structure
CodeNest/
  .gitignore, requirements.txt, manage.py, PROJECT_LOG.md
  config/ (settings.py, urls.py, ...)
  learning/ (views.py, urls.py, models.py, templates/learning/...)

### Concepts learned
venv, requirements.txt, git add/commit/push, client/server, request/response,
project vs app, view, URL pattern, include, templates, context, template
inheritance, named URLs

### Weak spots (revisit)
- Request/response: the response is content (HTML + status code), not "a copy of the browser"
- "Unreachable" vs "broken": a view with no URL is valid code that nothing calls
- Missing template variables fail silently, with no error
- Reason for {% url %} needed correcting; revisit in Phase 4
- Tends to skip checking questions and reporting what the cause of a bug was

### Next
Phase 2: data modeling. Topics, lessons, roadmap, progress move from Python
lists into a database using Django models and migrations.
Start with: study "relational database basics", then design tables on paper first.