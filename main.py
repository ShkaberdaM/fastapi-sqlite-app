from fastapi import FastAPI, Body
from fastapi.responses import FileResponse
from pydantic import BaseModel
import sqlite3
def create_db():
    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    cur.execute('''
    CREATE TABLE IF NOT EXISTS Users(
    id INTEGER Primary Key AUTOINCREMENT,
    username TEXT,
    age INTEGER
    )
    '''
                )

    conn.commit()
    conn.close()

create_db()

class Person(BaseModel):
    name: str
    age: int


app = FastAPI()

@app.get("/")
def root():
    return FileResponse("app/index.html")
@app.post("/hello")
def hello(person: Person):
    conn = sqlite3.connect("database.db")
    cur = conn.cursor()
    cur.execute('''
    INSERT INTO Users(username, age) 
    VALUES (?,?)''', (person.name, person.age))
    user_id = cur.lastrowid
    conn.commit()
    conn.close()
    return {"message": f"{person.name}, ваш возраст - {person.age}, ваш id:{user_id}"}
