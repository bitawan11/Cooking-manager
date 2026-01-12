from flask import Flask, jsonify, request
from flask_cors import CORS
import sqlite3
import os

app = Flask(__name__)
CORS(app)

DB_PATH = os.path.join(os.path.dirname(__file__), "database.db")

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

# ===== 食材一覧 =====
@app.route("/ingredients", methods=["GET"])
def get_ingredients():
    conn = get_db_connection()
    ingredients = conn.execute("SELECT * FROM ingredients").fetchall()
    conn.close()
    return jsonify([dict(i) for i in ingredients])

# ===== 食材追加 =====
@app.route("/ingredients", methods=["POST"])
def add_ingredient():
    data = request.get_json()
    conn = get_db_connection()
    conn.execute(
        "INSERT INTO ingredients (user_id, name, quantity, price) VALUES (?, ?, ?, ?)",
        (data["user_id"], data["name"], data["quantity"], data["price"])
    )
    conn.commit()
    conn.close()
    return jsonify({"status": "success"}), 201

# ===== 食材編集 =====
@app.route("/ingredients/<int:id>", methods=["PUT"])
def update_ingredient(id):
    data = request.get_json()
    conn = get_db_connection()
    conn.execute(
        "UPDATE ingredients SET name = ?, quantity = ?, price = ? WHERE id = ?",
        (data["name"], data["quantity"], data["price"], id)
    )
    conn.commit()
    conn.close()
    return jsonify({"status": "updated"})

# ===== 食材削除 =====
@app.route("/ingredients/<int:id>", methods=["DELETE"])
def delete_ingredient(id):
    conn = get_db_connection()
    conn.execute("DELETE FROM ingredients WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return jsonify({"status": "deleted"})

# ===== レシピ一覧取得 =====
@app.route("/recipes", methods=["GET"])
def get_recipes():
    conn = get_db_connection()
    recipes = conn.execute("SELECT * FROM recipes").fetchall()
    conn.close()
    return jsonify([dict(r) for r in recipes])

# ===== レシピ追加 =====
@app.route("/recipes", methods=["POST"])
def add_recipe():
    data = request.get_json()
    conn = get_db_connection()
    conn.execute(
        "INSERT INTO recipes (user_id, name) VALUES (?, ?)",
        (data["user_id"], data["name"])
    )
    conn.commit()
    conn.close()
    return jsonify({"status": "success"}), 201

# ===== レシピ編集 =====
@app.route("/recipes/<int:id>", methods=["PUT"])
def update_recipe(id):
    data = request.get_json()
    conn = get_db_connection()
    conn.execute(
        "UPDATE recipes SET name = ? WHERE id = ?",
        (data["name"], id)
    )
    conn.commit()
    conn.close()
    return jsonify({"status": "updated"})

# ===== レシピ削除 =====
@app.route("/recipes/<int:id>", methods=["DELETE"])
def delete_recipe(id):
    conn = get_db_connection()
    conn.execute("DELETE FROM recipes WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return jsonify({"status": "deleted"})

if __name__ == "__main__":
    app.run(debug=True)