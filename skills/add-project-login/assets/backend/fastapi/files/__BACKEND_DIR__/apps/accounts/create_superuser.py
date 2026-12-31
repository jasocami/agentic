# An entry point: nothing imports this module. If User gains string relationships to models of other apps,
# import those models here, so they resolve.
from config.settings import settings
from core.database import SessionLocal
from apps.accounts.services import ensure_superuser


def main() -> None:
    if not settings.admin_email or not settings.admin_password:
        print("ADMIN_EMAIL or ADMIN_PASSWORD not configured. Skipping admin creation.")
        return

    with SessionLocal() as db:
        user = ensure_superuser(
            db=db,
            email=str(settings.admin_email),
            password=settings.admin_password.get_secret_value(),
            name=settings.admin_name or "Admin",
        )
        print(f"Superuser ready: {user.email}")


if __name__ == "__main__":
    main()
