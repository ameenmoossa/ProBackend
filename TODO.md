# Migration Restore Checklist (Do Not Redesign)

## Plan Steps
- [x] 1) Restore boot-critical missing files for MongoDB/Motor (create `app/database/session.py` and any missing `app/models/*` required by imports)

- [x] 2) Make FastAPI app start successfully and ensure `/api/docs` loads

- [ ] 3) Restore MongoDB-backed repository implementations for existing repos (`user_repo`, `project_repo`, `task_repo`) without changing function signatures

- [ ] 4) Verify JWT auth flow end-to-end (register/login/protected routes)
- [ ] 5) Restore Subscription module completely (schema/model/repo/service/api routes) and add router to `app/main.py`
- [ ] 6) Ensure dashboard integration logic uses subscription data
- [ ] 7) Run route-level audit for frontend compatibility (pagination/filtering/validation/ObjectId conversions)
- [ ] 8) Final runtime verification: no import errors, CRUD works, subscriptions work, swagger loads

