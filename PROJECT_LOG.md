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


## Session 2: Phase 2 (data modeling) complete

### What we built
- Models: Topic, Lesson (FK to Topic, related_name=lessons, ordered by position),
  Lesson.prerequisites (ManyToMany to self, symmetrical=False, related_name=unlocks)
- Custom User model in accounts app (AbstractUser), AUTH_USER_MODEL set before any progress data
- Progress model: user (CASCADE), lesson (SET_NULL), completed_at, unique per user+lesson
- Admin registered for all models; topics page reads from the database via the ORM
- db.sqlite3 is in .gitignore; migrations are committed

### Decisions and why
- SET_NULL on Progress.lesson so deleted lessons do not erase learner history
- CASCADE on Progress.user so deleting an account removes that person's data
- Never store calculated values (lesson count is computed, not stored)
- Fix applied migrations with a new migration, never by editing the old one

### Concepts learned
database, tables, primary/foreign key, models, migrations, ORM (get/filter/order_by),
reverse relations, many-to-many, custom user model, admin

### Weak spots (revisit)
- ORM syntax and following relations (topic__name); writing the join query
- Why applied migrations are never edited
- Gitignore only affects untracked files
- Verify work and paste real output; do not answer from memory

### Next
Phase 3: authentication. Signup, login, logout, sessions and cookies.




## Session 3: Phase 3 (auth) complete

### What we built
- Django built-in login/logout under /accounts/ with our own templates
- Own signup view and SignUpForm (extends UserCreationForm, custom User model)
- Protected profile page using @login_required; shows username, email, date joined, completed lesson count
- Nav changes depending on whether the user is logged in; logout is a POST form

### Decisions and why
- Use Django's auth for login logic (security code); write our own pages and signup
- Logout is POST with CSRF token (a GET must never change state)
- Password reset postponed (needs email sending; not needed yet)
- Added a styling phase 4.5 after Phase 4

### Concepts learned
stateless HTTP, cookie vs session ID vs session, CSRF, GET vs POST, forms and is_valid,
Post/Redirect/Get, password hashing, login_required, next parameter, IDOR

### Weak spots (revisit)
- Tracing code line by line instead of answering from memory
- Reporting real output, not just "done"
- Slug purpose (still unanswered)

### Next
Phase 4: topic roadmap page (/topics/<slug>/), lesson page, mark-as-complete.




## Session 4: Phase 4 (core pages), nearly complete

### What we built
- Topic roadmap page /topics/<slug>/ and lesson page /topics/<slug>/<lesson-slug>/
- Lesson page requires login (product decision)
- Mark-as-complete: POST-only, login_required, get_or_create (idempotent)
- Roadmap shows completed lessons and progress percent, computed with one query

### Decisions and why
- Slugs in URLs, not ids (readable, stable, not guessable)
- Progress percent is calculated, never stored
- Lesson slug unique per topic, not globally

### Concepts learned
path converters, get_object_or_404, reverse relations in URLs, require_POST, get_or_create,
idempotency, N+1 queries, calculate-don't-store, division by zero

### Weak spots (revisit)
- Every code path must define every variable (two crashes from this pattern)
- Missing template variables fail silently; check context keys by eye
- Constraints: unique scope matters (per topic, not global)

### Next
Fix the three bugs above, Phase 4 quiz, then Phase 4.5 (CSS and static files), then Phase 5.