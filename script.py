from flask import Flask, request, jsonify
from flask_cors import CORS
import csv
import os

app = Flask(__name__)
CORS(app)

postal_data = {}
with open('kody.csv', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        kod = row['zipcode']
        dane = {
            "miasto": row['place'],
            "wojewodztwo": row['state'],
            "powiat": row['province'],
        }
        if kod not in postal_data:
            postal_data[kod] = []
        postal_data[kod].append(dane)

@app.route('/ping')
def ping():
    return {"status": "ok"}, 200

@app.route('/kod')
def get_city_info():
    kod = request.args.get('kod')
    if not kod:
        return jsonify({"error": "Brak kodu"}), 400
    dane = postal_data.get(kod)
    if not dane:
        return jsonify({"error": "Kod nieznany"}), 404
    return jsonify(dane)

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
