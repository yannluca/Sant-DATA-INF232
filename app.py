from flask import Flask, render_template, request, jsonify, send_file
import json
import os
import csv
import io
from datetime import datetime

app = Flask(__name__)

DATA_FILE = "/tmp/patients.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/submit", methods=["POST"])
def submit():
    data = request.get_json()
    if not data:
        return jsonify({"error": "Données invalides"}), 400

    required = ["nom", "age", "sexe", "poids", "taille", "tension_sys",
                "tension_dia", "glycemie", "cholesterol", "diagnostic"]
    for field in required:
        if field not in data or str(data[field]).strip() == "":
            return jsonify({"error": f"Champ manquant : {field}"}), 400

    try:
        age = int(data["age"])
        poids = float(data["poids"])
        taille = float(data["taille"])
        tension_sys = int(data["tension_sys"])
        tension_dia = int(data["tension_dia"])
        glycemie = float(data["glycemie"])
        cholesterol = float(data["cholesterol"])
    except ValueError:
        return jsonify({"error": "Valeurs numériques invalides"}), 400

    imc = round(poids / ((taille / 100) ** 2), 2)

    record = {
        "id": datetime.now().strftime("%Y%m%d%H%M%S%f"),
        "nom": data["nom"].strip(),
        "age": age,
        "sexe": data["sexe"],
        "poids": poids,
        "taille": taille,
        "imc": imc,
        "tension_sys": tension_sys,
        "tension_dia": tension_dia,
        "glycemie": glycemie,
        "cholesterol": cholesterol,
        "antecedents": data.get("antecedents", ""),
        "diagnostic": data["diagnostic"],
        "date_collecte": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    patients = load_data()
    patients.append(record)
    save_data(patients)

    return jsonify({"success": True, "imc": imc, "message": "Patient enregistré avec succès !"})

@app.route("/api/patients", methods=["GET"])
def get_patients():
    patients = load_data()
    return jsonify(patients)

@app.route("/api/stats", methods=["GET"])
def get_stats():
    patients = load_data()
    if not patients:
        return jsonify({"total": 0})

    ages = [p["age"] for p in patients]
    imcs = [p["imc"] for p in patients]
    glycemies = [p["glycemie"] for p in patients]

    diagnostics = {}
    for p in patients:
        d = p["diagnostic"]
        diagnostics[d] = diagnostics.get(d, 0) + 1

    sexes = {"M": 0, "F": 0}
    for p in patients:
        sexes[p["sexe"]] = sexes.get(p["sexe"], 0) + 1

    return jsonify({
        "total": len(patients),
        "age_moyen": round(sum(ages) / len(ages), 1),
        "imc_moyen": round(sum(imcs) / len(imcs), 2),
        "glycemie_moyenne": round(sum(glycemies) / len(glycemies), 2),
        "diagnostics": diagnostics,
        "sexes": sexes
    })

@app.route("/api/export/csv", methods=["GET"])
def export_csv():
    patients = load_data()
    if not patients:
        return jsonify({"error": "Aucune donnée"}), 404

    output = io.StringIO()
    fieldnames = ["id", "nom", "age", "sexe", "poids", "taille", "imc",
                  "tension_sys", "tension_dia", "glycemie", "cholesterol",
                  "antecedents", "diagnostic", "date_collecte"]
    writer = csv.DictWriter(output, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(patients)

    output.seek(0)
    return send_file(
        io.BytesIO(output.getvalue().encode("utf-8")),
        mimetype="text/csv",
        as_attachment=True,
        download_name="donnees_patients.csv"
    )

@app.route("/api/delete/<patient_id>", methods=["DELETE"])
def delete_patient(patient_id):
    patients = load_data()
    patients = [p for p in patients if p["id"] != patient_id]
    save_data(patients)
    return jsonify({"success": True})

if __name__ == "__main__":
    app.run(debug=True)
