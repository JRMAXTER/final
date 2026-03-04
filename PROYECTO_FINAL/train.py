import mysql.connector
import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib
import os

db = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)

query = "SELECT feature1, feature2, target FROM data"
df = pd.read_sql(query, db)

X = df[["feature1", "feature2"]]
y = df["target"]

model = LinearRegression()
model.fit(X, y)

joblib.dump(model, "model.pkl")
print("Modelo entrenado y guardado correctamente")