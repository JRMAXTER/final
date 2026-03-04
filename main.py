from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import mysql.connector
import joblib
import os

app = FastAPI()

DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
    "database": os.getenv("DB_NAME")
}

model = joblib.load("model.pkl")

class Item(BaseModel):
    feature1: float
    feature2: float
    target: float | None = None

def get_db():
    return mysql.connector.connect(**DB_CONFIG)

@app.get("/")
def test_endpoint():
    return {"message": "API funcionando correctamente"}

@app.post("/items")
def create_item(item: Item):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO data (feature1, feature2, target) VALUES (%s,%s,%s)",
        (item.feature1, item.feature2, item.target)
    )
    db.commit()
    return {"status": "Registro creado"}

@app.get("/items")
def read_items():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM data")
    return cursor.fetchall()

@app.put("/items/{id}")
def update_item(id: int, item: Item):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "UPDATE data SET feature1=%s, feature2=%s, target=%s WHERE id=%s",
        (item.feature1, item.feature2, item.target, id)
    )
    db.commit()
    return {"status": "Registro actualizado"}

@app.delete("/items/{id}")
def delete_item(id: int):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM data WHERE id=%s", (id,))
    db.commit()
    return {"status": "Registro eliminado"}

@app.post("/predict")
def predict(item: Item):
    prediction = model.predict([[item.feature1, item.feature2]])
    return {"prediction": prediction[0]}