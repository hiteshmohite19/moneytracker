from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm.session import Session
from .db_operations import DatabaseOperations

class PostgreSQL(DatabaseOperations):

    engine = create_engine(
        "postgresql://postgres@localhost:5432/moneytracker"
    )
    session: sessionmaker[Session] = sessionmaker(
            autocommit=False, autoflush=False, bind=engine
        )

    @classmethod
    def getDb(cls):
        db = cls.session()
        try:
            yield db
        finally:
            db.close()

    @classmethod
    def getEngine(cls):
        return cls.engine   

    def getById(self, id):
        return super().getById(id)

    @classmethod
    def execute_statement(cls, statement):
        with cls.session() as sess:
            return sess.execute(statement)