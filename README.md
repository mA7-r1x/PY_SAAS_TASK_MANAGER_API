# PY_SAAS_TASK_MANAGER_API
This project is a production-ready, secure, relational backend API for a SaaS-style project and task management system (similar to a mini-Jira or Trello). It handles multi-tenant data structures, ensuring users can only interact with information they own.

Key Features:
1) User Management & Auth: Secure account registration and login via hashed passwords (Bcrypt) and secure JWT tokens.
2) Relational Database Architecture: Houses a multi-table structure linking Users to Projects, and Projects to Tasks using Foreign Keys.
3) Strict Access Control: Enforces ownership validation so users can only view, create, or modify tasks within their own private projects.
4) Automated Documentation: Built with FastAPI, automatically generating interactive API documentation (Swagger UI) at the /docs endpoint.
