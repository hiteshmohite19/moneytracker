from abc import ABC, abstractmethod
from sqlalchemy import Select

class DatabaseOperations(ABC):

    @abstractmethod
    def getById(self, id):
        pass

    @abstractmethod
    def getData(self, select: str, ):
        pass

    @abstractmethod
    def execute_statement(cls, statement):
        pass
