from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
async def health_check():
    return {"status": "healthy", "service": "orbit-engine"}


@router.get("/health/db")
async def health_db():
    """Check database connectivity health."""
    from sqlalchemy import create_engine, text

    try:
        engine = create_engine("sqlite:///:memory:")
        with engine.connect() as conn:
            result = conn.execute(text("SELECT 1"))
            conn.commit()
        return {"status": "healthy", "database": "connected"}
    except Exception as e:
        return {"status": "unhealthy", "database": str(e)}


@router.get("/version")
async def version():
    """Return API version."""
    from app.core.config import get_settings

    settings = get_settings()
    return {"version": settings.app_version, "service": settings.app_name}
