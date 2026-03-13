from app.api.routers import ai, analytics, appointments, audit, auth, billing, cloud, dashboard, emergency, emr, health, hr, iam, insurance, integration, inventory, lab, ot, patients, pharmacy, radiology, security, users

router_configs: list[tuple[str, object]] = [
    ("health", health.router),
    ("auth", auth.router),
    ("dashboard", dashboard.router),
    ("cloud", cloud.router),
    ("iam", iam.router),
    ("users", users.router),
    ("patients", patients.router),
    ("appointments", appointments.router),
    ("emr", emr.router),
    ("ai", ai.router),
    ("lab", lab.router),
    ("radiology", radiology.router),
    ("pharmacy", pharmacy.router),
    ("billing", billing.router),
    ("insurance", insurance.router),
    ("inventory", inventory.router),
    ("ot", ot.router),
    ("emergency", emergency.router),
    ("hr", hr.router),
    ("analytics", analytics.router),
    ("audit", audit.router),
    ("security", security.router),
    ("integration", integration.router),
]

all_routers = [router for _, router in router_configs]
