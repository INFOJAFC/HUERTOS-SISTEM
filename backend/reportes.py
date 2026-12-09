from datetime import date
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from sqlalchemy import func
from extensions import db
from models import Cosecha, Siembra, Cultivo

reportes_bp = Blueprint("reportes", __name__, url_prefix="/api/reportes")

@reportes_bp.get("/produccion")
@jwt_required()
def produccion():
    # 1. Leer las fechas que vienen en la URL
    try:
        desde = date.fromisoformat(request.args.get("desde", ""))
        hasta = date.fromisoformat(request.args.get("hasta", ""))
    except ValueError:
        return jsonify(error="Envía desde y hasta con formato AAAA-MM-DD"), 400
    if desde > hasta:
        return jsonify(error="La fecha inicial es mayor que la final"), 400

    # 2. Sumar los kilos de cada cultivo
    filas = (db.session.query(
                 Cultivo.nombre,
                 func.count(Cosecha.id),
                 func.sum(Cosecha.cantidad_kg))
             .select_from(Cosecha)
             .join(Siembra, Cosecha.siembra_id == Siembra.id)
             .join(Cultivo, Siembra.cultivo_id == Cultivo.id)
             .filter(Cosecha.fecha_cosecha.between(desde, hasta))
             .group_by(Cultivo.id, Cultivo.nombre)
             .order_by(func.sum(Cosecha.cantidad_kg).desc())
             .all())

    # 3. Preparar la respuesta
    detalle = [{"cultivo": nombre, "cosechas": veces, "total_kg": float(total)}
               for nombre, veces, total in filas]
    total_general = round(sum(f["total_kg"] for f in detalle), 2)
    return jsonify(detalle=detalle, total_general_kg=total_general)