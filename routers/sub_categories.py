from fastapi import APIRouter, Depends, Request
from sqlalchemy import select
from db.postgresql import PostgreSQL
from sqlalchemy.orm.session import Session
from models.categories_model import SubCategories
from models.response_model import ResponseModel
from services.categories_service import CategoriesService
from services.sub_categories_service import SubCategoriesService

router = APIRouter()


@router.post("/sub_category")
async def sub_categories(
    subcategory: SubCategories,
    request: Request,
    sub_categories_service=Depends(SubCategoriesService),
    db: Session = Depends(PostgreSQL.getDb),
):
    sub_category = sub_categories_service.addSubCategory(db, subcategory)
    return sub_category


@router.get("/{subcategory_id}/sub_category")
async def delete_sub_category(
    subcategory_id: str,
    request: Request,
    sub_categories_service=Depends(SubCategoriesService),
    db: Session = Depends(PostgreSQL.getDb),
):
    resp = sub_categories_service.deleteSubCategory(db, subcategory_id)
    return resp
