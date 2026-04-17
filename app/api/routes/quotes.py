from fastapi import APIRouter, Depends, Response, status
from fastapi.responses import StreamingResponse

from app.models.user import User
from app.schemas.quote import QuoteCreate, QuoteRead, QuoteUpdate
from app.services import quote_service
from app.utils.dependencies import DbSession, get_current_user
from app.utils.pdf import build_quote_pdf

router = APIRouter()


@router.get("", response_model=list[QuoteRead], summary="Lista cotizaciones")
def list_quotes(db: DbSession, current_user: User = Depends(get_current_user)) -> list[QuoteRead]:
    return quote_service.list_quotes(db, current_user.id)


@router.post("", response_model=QuoteRead, status_code=status.HTTP_201_CREATED, summary="Crea una cotizacion")
def create_quote(
    payload: QuoteCreate,
    db: DbSession,
    current_user: User = Depends(get_current_user),
) -> QuoteRead:
    return quote_service.create_quote(db, current_user.id, payload)


@router.get("/{quote_id}", response_model=QuoteRead, summary="Obtiene una cotizacion")
def get_quote(quote_id: int, db: DbSession, current_user: User = Depends(get_current_user)) -> QuoteRead:
    return quote_service.get_quote_or_404(db, quote_id, current_user.id)


@router.put("/{quote_id}", response_model=QuoteRead, summary="Actualiza una cotizacion")
def update_quote(
    quote_id: int,
    payload: QuoteUpdate,
    db: DbSession,
    current_user: User = Depends(get_current_user),
) -> QuoteRead:
    return quote_service.update_quote(db, quote_id, current_user.id, payload)


@router.delete("/{quote_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Elimina una cotizacion")
def delete_quote(quote_id: int, db: DbSession, current_user: User = Depends(get_current_user)) -> Response:
    quote_service.delete_quote(db, quote_id, current_user.id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.get("/{quote_id}/pdf", summary="Genera el PDF corporativo de la cotizacion")
def get_quote_pdf(quote_id: int, db: DbSession, current_user: User = Depends(get_current_user)) -> StreamingResponse:
    quote = quote_service.get_quote_or_404(db, quote_id, current_user.id)
    pdf_bytes = build_quote_pdf(quote)
    headers = {"Content-Disposition": f'inline; filename="{quote.folio}.pdf"'}
    return StreamingResponse(iter([pdf_bytes]), media_type="application/pdf", headers=headers)
