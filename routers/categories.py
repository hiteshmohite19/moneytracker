from fastapi import APIRouter, Depends, Request
from sqlalchemy import select
from db.postgresql import PostgreSQL
from sqlalchemy.orm.session import Session
from models.categories_model import Category, CategoryPublic
from models.response_model import ResponseModel
from services.categories_service import CategoriesService

router = APIRouter()


@router.get("/{user_id}/categories")
async def get_categories(
    user_id: str,
    request: Request,
    categories_service=Depends(CategoriesService),
    db: Session = Depends(PostgreSQL.getDb),
):
    user_categories = categories_service.get_user_categories()
    return


@router.post("/categories")
async def add_categories(
    request: Request, category: Category, db: Session = Depends(PostgreSQL.getDb)
):
    with db as session:
        session.add(category)
        session.commit()
        session.refresh(category)
        return ResponseModel(data=category)


@router.get("/categories")
async def list_categories(request: Request, db: Session = Depends(PostgreSQL.getDb), categories_service=Depends(CategoriesService)):
    resp = categories_service.getCategories(db)
    return resp


@router.get("/{category_id}/category")
async def get_category(category_id: int, 
    db: Session = Depends(PostgreSQL.getDb),
    categories_service=Depends(CategoriesService)
):
    resp = categories_service.getCategorySubCategories(db)
    return resp


@router.get("/{user_category_id}/delete_category")
async def delete_category(
    user_category_id: int,
    request: Request,
    db: Session = Depends(PostgreSQL.getDb),
    categories_service=Depends(CategoriesService),
):
    resp = categories_service.deleteCategory(db, user_category_id)
    return resp
