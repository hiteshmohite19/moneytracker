from sqlalchemy import select
from db.postgresql import PostgreSQL
from models.categories_model import Category, SubCategories
from models.response_model import ResponseModel
from models.user_model import UserCategories


class CategoriesService:

    def __init__(self):
        pass

    @staticmethod
    def getCategories(db):
        with db as session:
            categories = session.execute(select(Category)).mappings().all()
            return ResponseModel(data=categories, success=False)

    @staticmethod
    def deleteCategory(db, category_id):
        with db as session:
            user_category = session.get(UserCategories, category_id)
            session.delete(user_category)
            session.commit()
            return ResponseModel(message="Deleted", success=False)


    @staticmethod
    def getCategorySubCategories(db, category_id):
        with db as session:
            user_sub_categories = session.execute(
                select(UserCategories, SubCategories)
                .join(SubCategories)
                .where(UserCategories.id == category_id)
            )
            return ResponseModel(data=user_sub_categories, success=False)
