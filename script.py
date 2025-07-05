from flask import Flask, request, jsonify
from flask_cors import CORS
import csv
import os

app = Flask(__name__)
CORS(app)

postal_data = {}
postal_data_latlong = {}

with open('kody.csv', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        kod = row['zipcode']

        dane_podstawowe = {
            "miasto": row['place'],
            "wojewodztwo": row['state'],
            "powiat": row['province'],
        }

        dane_z_longlat = {
            **dane_podstawowe,
            "longitude": row['longitude'],
            "latitude": row['latitude'],
        }

        postal_data.setdefault(kod, []).append(dane_podstawowe)
        postal_data_latlong.setdefault(kod, []).append(dane_z_longlat)

@app.route('/ping')
def ping():
    return {"status": "ok"}, 200


@app.route('/miasto')
def get_by_city():
    name = request.args.get('name')
    if not name:
        return jsonify({"error": "Brak nazwy miasta"}), 400


    wyniki = []
    for kod, wpisy in postal_data.items():
        for wpis in wpisy:
            if wpis['miasto'].lower() == name.lower():
                wyniki.append({
                    "kod": kod,
                    **wpis
                })

    if not wyniki:
        return jsonify({"error": "Nie znaleziono miasta"}), 404
    return jsonify(wyniki)

@app.route('/kod')
def get_city_info():
    kod = request.args.get('kod')
    if not kod:
        return jsonify({"error": "Brak kodu"}), 400
    dane = postal_data.get(kod)
    if not dane:
        return jsonify({"error": "Kod nieznany"}), 404
    return jsonify(dane)

@app.route('/kod/latlang')
def get_city_info_with_coords():
    kod = request.args.get('kod')
    if not kod:
        return jsonify({"error": "Brak kodu"}), 400
    dane = postal_data_latlong.get(kod)
    if not dane:
        return jsonify({"error": "Kod nieznany"}), 404
    return jsonify(dane)

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
