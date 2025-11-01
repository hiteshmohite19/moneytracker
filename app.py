from fastapi import FastAPI
from sqlmodel import SQLModel
from db.postgresql import PostgreSQL
from middleware.request_handler import RequestHandler
# routers
from routers import users
from routers import categories
from routers import sub_categories

app = FastAPI()
app.add_middleware(RequestHandler)

@app.on_event("startup")
async def startup_event():
    db = PostgreSQL.getDb()
    # SQLModel.metadata.create_all(PostgreSQL.getEngine())


app.include_router(users.router, tags=["Users"])
app.include_router(categories.router, tags=["Categories"])
app.include_router(sub_categories.router, tags=["Sub Categories"])
