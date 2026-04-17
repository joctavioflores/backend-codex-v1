from fastapi import APIRouter

router = APIRouter()


@router.get("/health", summary="Verifica el estado del servicio")
def healthcheck() -> dict[str, str]:
    return {"status": "ok"}
