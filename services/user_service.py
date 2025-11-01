from sqlalchemy import select
from db.postgresql import PostgreSQL
from models.response_model import ResponseModel
from models.user_model import UserCategories, Users
from services.categories_service import CategoriesService
from sqlalchemy.orm import joinedload, selectinload


class UserService:

    # @staticmethod
    def register_user(db, user):
        with db as session:
            try:
                session.add(user)
                session.commit()
                session.refresh(user)
                category_master = CategoriesService.getCategories(db).get("data",[])
                for category in category_master:
                    user_category = UserCategories(user_id=user.id, category=category['Category'].category)
                    session.add(user_category)
                    session.commit()
                return ResponseModel(data=user)
            except Exception as e:
                print(e)
                session.rollback()

    # @staticmethod
    def userlogin(db, token):
        with db as session:
            statement = (
                select(Users)
                .options(joinedload(Users.categories))
                .where(Users.email == token.email)
            )
            user = session.execute(statement).unique().one()
            user['categories'] = user[0].categories
            return user

    def get_user_categories(db, id):
        with db as session:
            categories = session.execute(
                select(UserCategories).where(UserCategories.user_id == id)
            ).mappings().all()
            return categories
