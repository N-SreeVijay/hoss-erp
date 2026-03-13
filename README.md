MediCore ERP Full Product (FastAPI + PostgreSQL)

What is included
- Full FastAPI backend project structure
- PostgreSQL integration with SQLAlchemy
- Route modules for all major ERP domains
- Role-based access control for all hospital roles
- Persistent user-password auth using JWT signed tokens
- Dynamic frontend menu visibility based on active role permissions
- Audit entries for authorization denials
- Database models and startup seed data
- Frontend served by FastAPI
- Existing UI preserved in index.html

Project structure
- app/main.py: FastAPI app, routing, startup, static serving
- app/api/routers/: domain routing files
- app/models/: SQLAlchemy models
- app/schemas/: Pydantic schemas
- app/db/: DB base, session, seed
- docker-compose.yml: PostgreSQL service

Run locally
1. Start PostgreSQL
   docker compose up -d

2. Create Python environment and install dependencies
   pip install -r requirements.txt

3. Copy environment
   copy .env.example .env

4. Run API
   python run.py

5. Open application
   http://localhost:8000

Key API endpoints
- /api/health
- /api/dashboard/summary
- /api/patients
- /api/appointments
- /api/users
- /api/lab/orders
- /api/pharmacy/prescriptions
- /api/billing/invoices
- /api/emergency/cases
- /api/audit/logs
- /api/cloud/metrics
- /api/admin/analytics
- /api/admin/security
- /api/admin/integrations
- /api/admin/hr

RBAC
- Auth methods supported:
   - Bearer JWT token: `Authorization: Bearer <jwt>`
- Role matrix endpoint: `/api/auth/permissions`
- Current role endpoint: `/api/auth/me`

Login endpoint
- `POST /api/auth/login`
- Body:
   - `email`
   - `password`

Seeded demo users
- `admin@medicore.local` / `admin123`
- `rajan@medicore.local` / `doctor123`
- `sunitha@medicore.local` / `nurse123`
- `reema@medicore.local` / `reception123`

Separate login for each role
- super_admin: `admin@medicore.local` / `admin123`
- admin: `admin.role@medicore.local` / `adminrole123`
- doctor: `rajan@medicore.local` / `doctor123`
- nurse: `sunitha@medicore.local` / `nurse123`
- receptionist: `reema@medicore.local` / `reception123`
- pharmacist: `pharmacist@medicore.local` / `pharmacy123`
- lab_technician: `labtech@medicore.local` / `labtech123`
- radiology_technician: `radiology@medicore.local` / `radiology123`
- billing_staff: `billing@medicore.local` / `billing123`
- insurance_coordinator: `insurance@medicore.local` / `insurance123`
- inventory_manager: `inventory@medicore.local` / `inventory123`
- ot_manager: `otmanager@medicore.local` / `otmanager123`
- emergency_staff: `er@medicore.local` / `emergency123`
- hr_manager: `hr@medicore.local` / `hr123`
- analyst: `analyst@medicore.local` / `analyst123`
- auditor: `auditor@medicore.local` / `auditor123`
- security_officer: `security@medicore.local` / `security123`
- integration_admin: `integration@medicore.local` / `integration123`
- patient: `patient@medicore.local` / `patient123`

Hospital roles
- super_admin
- admin
- doctor
- nurse
- receptionist
- pharmacist
- lab_technician
- radiology_technician
- billing_staff
- insurance_coordinator
- inventory_manager
- ot_manager
- emergency_staff
- hr_manager
- analyst
- auditor
- security_officer
- integration_admin
- patient
