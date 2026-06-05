from minibase import Database


def create():
    database = Database()
    database.create()
    return database

def load():
    database = Database()
    database.load()
    return database


database:Database = create()
