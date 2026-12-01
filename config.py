from sqlalchemy import *
from sqlalchemy.orm import Session


class DBSettings():
    @staticmethod
    def get_session():
        engine = create_engine("postgresql+psycopg2://postgres:postgres@localhost:5433/testtest")
        return Session(bind=engine)
