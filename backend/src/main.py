from flask import Flask, jsonify, request

from extract import extract_weather
from load import load_to_csv
from transform import transform_weather

app = Flask(__name__)


@app.route("/weather")
def get_weather():
    city = request.args.get("city", "Muscat")

    try:
        raw_data = extract_weather(city)
        transformed_data = transform_weather(raw_data)
        load_to_csv(transformed_data)
        return jsonify(transformed_data)
    except Exception as exc:
        return jsonify({"error": str(exc)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
