# personal-notes-manager-45128-45137

Personal Notes Manager backend (Django + DRF).

API Base: /api/

Health:
- GET /api/health/ -> {"message": "Server is up!"}

Notes CRUD:
- POST /api/notes/            body: {"title": "My note", "content": "text..."}
- GET /api/notes/
- GET /api/notes/{id}/
- PUT /api/notes/{id}/        body: {"title": "...", "content": "..."}
- PATCH /api/notes/{id}/      body: {"title": "..."} or {"content": "..."}
- DELETE /api/notes/{id}/

Notes model fields:
- id, title (required), content, created_at, updated_at

OpenAPI/Docs:
- Swagger UI: /docs
- ReDoc: /redoc
- Raw schema: /swagger.json

Notes:
- Uses SQLite by default, no environment variables required.
- Admin available at /admin (Note model registered).
- Title is required and trimmed in validation.