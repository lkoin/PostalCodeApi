from flask import Flask, request, jsonify
import csv

app = Flask(__name__)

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


@app.route('/ping', methods=['GET'])
def ping():
    return {"status": "ok"}, 200

@app.route('/kod', methods=['GET'])
def get_city_info():
    kod = request.args.get('kod')
    if not kod:
        return jsonify({"error": "Brak kodu"}), 400
    dane = postal_data.get(kod)
    if not dane:
        return jsonify({"error": "Kod nieznany"}), 404
    return jsonify(dane)

if __name__ == '__main__':
    app.run(debug=True)
