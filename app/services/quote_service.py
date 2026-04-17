from decimal import Decimal

from fastapi import HTTPException, status
from sqlalchemy.orm import Session, joinedload

from app.models.product import Product
from app.models.quote import Quote, QuoteItem
from app.schemas.quote import QuoteCreate, QuoteUpdate


def _build_quote_items(db: Session, quote: Quote, items_data: list[dict]) -> Decimal:
    total = Decimal("0.00")
    for item in items_data:
        product = db.query(Product).filter(Product.id == item["product_id"]).first()
        if not product:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Producto {item['product_id']} no encontrado.")

        subtotal = product.price * item["quantity"]
        quote_item = QuoteItem(
            product_id=product.id,
            product_name=product.name,
            quantity=item["quantity"],
            unit_price=product.price,
            subtotal=subtotal,
        )
        quote.items.append(quote_item)
        total += subtotal
    return total


def _next_folio(db: Session) -> str:
    count = db.query(Quote).count() + 1
    return f"COT-{count:05d}"


def list_quotes(db: Session, user_id: int) -> list[Quote]:
    return (
        db.query(Quote)
        .options(joinedload(Quote.items))
        .filter(Quote.user_id == user_id)
        .order_by(Quote.id.desc())
        .all()
    )


def get_quote_or_404(db: Session, quote_id: int, user_id: int) -> Quote:
    quote = (
        db.query(Quote)
        .options(joinedload(Quote.items))
        .filter(Quote.id == quote_id, Quote.user_id == user_id)
        .first()
    )
    if not quote:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Cotizacion no encontrada.")
    return quote


def create_quote(db: Session, user_id: int, payload: QuoteCreate) -> Quote:
    quote = Quote(
        folio=_next_folio(db),
        customer_name=payload.customer_name,
        customer_email=payload.customer_email,
        notes=payload.notes,
        status=payload.status,
        user_id=user_id,
        total=Decimal("0.00"),
    )
    db.add(quote)
    quote.total = _build_quote_items(db, quote, [item.model_dump() for item in payload.items])
    db.commit()
    db.refresh(quote)
    return get_quote_or_404(db, quote.id, user_id)


def update_quote(db: Session, quote_id: int, user_id: int, payload: QuoteUpdate) -> Quote:
    quote = get_quote_or_404(db, quote_id, user_id)
    quote.customer_name = payload.customer_name
    quote.customer_email = payload.customer_email
    quote.notes = payload.notes
    quote.status = payload.status
    quote.items.clear()
    quote.total = _build_quote_items(db, quote, [item.model_dump() for item in payload.items])
    db.commit()
    db.refresh(quote)
    return get_quote_or_404(db, quote.id, user_id)


def delete_quote(db: Session, quote_id: int, user_id: int) -> None:
    quote = get_quote_or_404(db, quote_id, user_id)
    db.delete(quote)
    db.commit()
