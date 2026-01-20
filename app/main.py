from flask import Flask, jsonify
import dask.dataframe as dd
from sqlalchemy import create_engine

app = Flask(__name__)

DB_URL = "sqlite:///data.db"
engine = create_engine(DB_URL)

# ROUTE UTAMA (BIAR TIDAK 404)
@app.route("/")
def home():
    return "Aplikasi UAS Parallel Programming - Flask + Dask"

# ROUTE WAJIB UAS
@app.route("/list")
def list_data():
    df = dd.read_sql_table("items", DB_URL, index_col="id")
    result = df.compute()
    return jsonify(result.to_dict(orient="records"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8123)
