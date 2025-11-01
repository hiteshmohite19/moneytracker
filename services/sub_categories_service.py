from sqlalchemy import select
from db.postgresql import PostgreSQL
from models.categories_model import Category, SubCategories
from models.response_model import ResponseModel
from models.user_model import UserCategories


class SubCategoriesService:

    def __init__(self):
        pass

    @staticmethod
    def addSubCategory(db, sub_category):
        with db as session:
            session.add(sub_category)
            session.commit()
            session.refresh(sub_category)
            return ResponseModel(data=sub_category)

    @staticmethod
    def deleteSubCategory(db, sub_category_id):
        with db as session:
            sub_category = session.get(SubCategories, sub_category_id)
            session.delete(sub_category)
            session.commit()
            return ResponseModel(message="Deleted")

    # @staticmethod
    # def getCategorySubCategories(db, category_id):
    #     with db as session:
    #         user_sub_categories = session.execute(
    #             select(UserCategories, SubCategories)
    #             .join(SubCategories)
    #             .where(UserCategories.id == category_id)
    #         )
    #         return ResponseModel(data=user_sub_categories, success=False)
