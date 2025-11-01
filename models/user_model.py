from typing import Optional
from sqlmodel import Field, DateTime, Relationship
from .base_model import TimestampModel
from config.constants import CommonConstants
from pydantic import BaseModel
from datetime import datetime


# class UserSubCategories(TimestampModel, table=True):
#     user_category_id: int = Field(nullable=False, foreign_key="usercategories.id")
#     sub_category: str = Field(min_length=3)


class Users(TimestampModel, table=True):
    first_name: str = Field(min_length=5)
    last_name: str = Field(min_length=5)
    email: str = Field(min_length=5, unique=True, regex=CommonConstants.email_regex)
    mobile: str = Field(
        unique=True, min_length=10, max_length=10, regex=CommonConstants.mobile_regex
    )
    last_login: datetime = DateTime()
    categories: list["UserCategories"] = Relationship(back_populates="user")


class UserCategories(TimestampModel, table=True):
    user_id: Optional[int] = Field(foreign_key="users.id")
    category: str = Field(nullable=False, min_length=3)
    user: Optional[Users] = Relationship(back_populates="categories")

class GoogleToken(BaseModel):
    email: str
