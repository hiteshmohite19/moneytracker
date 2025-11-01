from sqlmodel import Field

from models.user_model import UserCategories
from .base_model import TimestampModel


class Category(TimestampModel, table=True):
    category: str = Field(unique=True, min_length=3)


class CategoryPublic(Category):
    id: int


class SubCategories(TimestampModel, table=True):
    sub_category: str = Field(nullable=False, min_length=5)
    category_id: int = Field(foreign_key="usercategories.id")