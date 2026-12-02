from flask import Flask, render_template, jsonify, request
import sqlite3

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/rooms", methods=["GET"])
def get_rooms():
    connection = sqlite3.connect("escape.db")
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, name, genre, horror, live_actor
        FROM room
        ORDER BY name
    """)

    rows = cursor.fetchall()
    connection.close()

    rooms = []

    for row in rows:
        rooms.append({
            "id": row["id"],
            "name": row["name"],
            "genre": row["genre"],
            "horror": row["horror"],
            "live_actor": row["live_actor"]
        })

    return jsonify(rooms)


@app.route("/api/rooms/horror", methods=["GET"])
def get_horror_rooms():
    connection = sqlite3.connect("escape.db")
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, name, genre, horror, live_actor
        FROM room
        WHERE horror = 1
        ORDER BY name
    """)

    rows = cursor.fetchall()
    connection.close()

    rooms = []

    for row in rows:
        rooms.append({
            "id": row["id"],
            "name": row["name"],
            "genre": row["genre"],
            "horror": row["horror"],
            "live_actor": row["live_actor"]
        })

    return jsonify(rooms)


@app.route("/api/rooms", methods=["POST"])
def add_room():
    data = request.get_json()

    connection = sqlite3.connect("escape.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO room (name, genre, horror, live_actor)
        VALUES (?, ?, ?, ?)
    """, (
        data["name"],
        data["genre"],
        data["horror"],
        data["live_actor"]
    ))

    connection.commit()
    connection.close()

    return jsonify({"message": "Raum wurde hinzugefügt."})


@app.route("/api/rooms/<int:id>", methods=["PUT"])
def update_room(id):
    data = request.get_json()

    connection = sqlite3.connect("escape.db")
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE room
        SET name = ?, genre = ?, horror = ?, live_actor = ?
        WHERE id = ?
    """, (
        data["name"],
        data["genre"],
        data["horror"],
        data["live_actor"],
        id
    ))

    connection.commit()
    connection.close()

    return jsonify({"message": "Raum wurde geändert."})


@app.route("/api/rooms/<int:id>", methods=["DELETE"])
def delete_room(id):
    connection = sqlite3.connect("escape.db")
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM room
    """)

    connection.commit()
    connection.close()

    return jsonify({"message": "Raum wurde gelöscht."})


if __name__ == "__main__":
    app.run(debug=True)
