from fastapi import APIRouter, Depends, Response, status

from app.models.user import User
from app.schemas.product import ProductCreate, ProductRead, ProductUpdate
from app.services import product_service
from app.utils.dependencies import DbSession, get_current_user

router = APIRouter()


@router.get("", response_model=list[ProductRead], summary="Lista productos")
def list_products(db: DbSession, _: User = Depends(get_current_user)) -> list[ProductRead]:
    return product_service.list_products(db)


@router.post("", response_model=ProductRead, status_code=status.HTTP_201_CREATED, summary="Crea un producto")
def create_product(payload: ProductCreate, db: DbSession, _: User = Depends(get_current_user)) -> ProductRead:
    return product_service.create_product(db, payload)


@router.get("/{product_id}", response_model=ProductRead, summary="Obtiene un producto")
def get_product(product_id: int, db: DbSession, _: User = Depends(get_current_user)) -> ProductRead:
    return product_service.get_product_or_404(db, product_id)


@router.put("/{product_id}", response_model=ProductRead, summary="Actualiza un producto")
def update_product(
    product_id: int,
    payload: ProductUpdate,
    db: DbSession,
    _: User = Depends(get_current_user),
) -> ProductRead:
    return product_service.update_product(db, product_id, payload)


@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Elimina un producto")
def delete_product(product_id: int, db: DbSession, _: User = Depends(get_current_user)) -> Response:
    product_service.delete_product(db, product_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
