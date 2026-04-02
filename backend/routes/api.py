from flask import Blueprint, request, jsonify
from database.db import get_connection
from services.logic import (
    calculate_co2_drop,
    predict_strength,
    calculate_carbon_credits,
    get_quality_status
)
from utils.helpers import format_response

api_routes = Blueprint("api_routes", __name__)


# 🔹 Start Batch
@api_routes.route("/start_batch", methods=["POST"])
def start_batch():
    data = request.json

    batch_name = data["batch_name"]
    initial_co2 = data["initial_co2"]

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO batches (batch_name, initial_co2, status) VALUES (?, ?, ?)",
        (batch_name, initial_co2, "In Progress")
    )

    batch_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return jsonify(format_response({
        "batch_id": batch_id
    }, "Batch started"))


# 🔹 End Batch
@api_routes.route("/end_batch", methods=["POST"])
def end_batch():
    data = request.json

    batch_id = data["batch_id"]
    final_co2 = data["final_co2"]

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT initial_co2 FROM batches WHERE id = ?",
        (batch_id,)
    )

    result = cursor.fetchone()

    if not result:
        return jsonify({"error": "Batch not found"}), 404

    initial_co2 = result[0]

    co2_drop = calculate_co2_drop(initial_co2, final_co2)
    strength = predict_strength(co2_drop)
    credits = calculate_carbon_credits(co2_drop)
    status = get_quality_status(strength)

    cursor.execute("""
        UPDATE batches
        SET final_co2 = ?, co2_absorbed = ?, carbon_credits = ?, strength = ?, status = ?
        WHERE id = ?
    """, (final_co2, co2_drop, credits, strength, status, batch_id))

    conn.commit()
    conn.close()

    return jsonify(format_response({
        "co2_absorbed": co2_drop,
        "strength": strength,
        "carbon_credits": credits,
        "status": status
    }, "Batch completed"))


# 🔹 Live Sensor Data (FOR IoT 🔌)
@api_routes.route("/sensor_data", methods=["POST"])
def sensor_data():
    data = request.json

    co2 = data["co2"]
    temp = data.get("temperature", None)
    humidity = data.get("humidity", None)

    return jsonify(format_response({
        "co2": co2,
        "temperature": temp,
        "humidity": humidity
    }, "Sensor data received"))
    

# 🔹 Get All Batches
@api_routes.route("/batches", methods=["GET"])
def get_batches():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM batches")
    rows = cursor.fetchall()

    conn.close()

    data = []
    for row in rows:
        data.append({
            "id": row[0],
            "batch_name": row[1],
            "initial_co2": row[2],
            "final_co2": row[3],
            "co2_absorbed": row[4],
            "carbon_credits": row[5],
            "strength": row[6],
            "status": row[7],
            "timestamp": row[8]
        })

    return jsonify(format_response(data))