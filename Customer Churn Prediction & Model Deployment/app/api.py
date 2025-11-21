from flask import Blueprint, jsonify
from .utils import load_data
from .models import preprocess
import json

api_bp = Blueprint("api", __name__)

@api_bp.route("/preview")
def preview():
    df = load_data()
    data = json.loads(df.head(10).to_json(orient="records"))
    return jsonify(data)

@api_bp.route("/stats")
def stats():
    df = preprocess(load_data())
    numeric = df.select_dtypes("number")

    stats = {
        "mean": numeric.mean().to_dict(),
        "median": numeric.median().to_dict(),
        "mode": numeric.mode().iloc[0].to_dict()
    }
    return jsonify(stats)

@api_bp.route("/corr")
def corr():
    df = preprocess(load_data())
    data = json.loads(df.corr().to_json())
    return jsonify(data)

@api_bp.route("/cov")
def cov():
    df = preprocess(load_data())
    data = json.loads(df.cov().to_json())
    return jsonify(data)
