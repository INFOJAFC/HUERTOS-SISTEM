from datetime import date
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from extensions import db
from models import Cosecha, Siembra, Parcela
from permisos import solo_admin

cosechas_bp = Blueprint("cosechas", __name__, url_prefix="/api/cosechas")

# REGISTRAR una cosecha
@cosechas_bp.post("")
@jwt_required()
def crear():
    datos = request.get_json(silent=True) or {}
    try:
        siembra_id = int(datos.get("siembra_id"))
        kilos = float(datos.get("cantidad_kg"))
        fecha = date.fromisoformat(str(datos.get("fecha_cosecha")))
    except (TypeError, ValueError):
        return jsonify(error="Revisa los números y la fecha (AAAA-MM-DD)"), 400

    siembra = db.session.get(Siembra, siembra_id)
    if not siembra:
        return jsonify(error="Esa siembra no existe"), 404
    if not 0 < kilos <= 99999999 or not siembra.fecha_siembra <= fecha <= date.today():
        return jsonify(error="Cantidad o fecha no válidas"), 400

    cosecha = Cosecha(siembra_id=siembra_id, fecha_cosecha=fecha,
                      cantidad_kg=kilos,
                      observaciones=str(datos.get("observaciones", ""))[:255])
    siembra.estado = "cosechado"
    db.session.add(cosecha)
    db.session.commit()
    return jsonify(cosecha.a_dict()), 201

# HISTORIAL de una parcela
@cosechas_bp.get("/parcela/<int:parcela_id>")
@jwt_required()
def historial(parcela_id):
    db.get_or_404(Parcela, parcela_id)
    lista = (Cosecha.query.join(Siembra)
             .filter(Siembra.parcela_id == parcela_id)
             .order_by(Cosecha.fecha_cosecha.desc())
             .all())
    return jsonify([c.a_dict() for c in lista])

@cosechas_bp.put("/<int:id>")
@jwt_required()
def editar(id):
    cosecha = db.get_or_404(Cosecha, id)
    datos = request.get_json(silent=True) or {}
    try:
        kilos = float(datos.get("cantidad_kg"))
        fecha = date.fromisoformat(str(datos.get("fecha_cosecha")))
    except (TypeError, ValueError):
        return jsonify(error="Revisa los kilos y la fecha"), 400
    if not 0 < kilos <= 99999999 or not cosecha.siembra.fecha_siembra <= fecha <= date.today():
        return jsonify(error="Cantidad o fecha no válidas"), 400

    cosecha.cantidad_kg = kilos
    cosecha.fecha_cosecha = fecha
    cosecha.observaciones = str(datos.get("observaciones", ""))[:255]
    db.session.commit()
    return jsonify(cosecha.a_dict())

@cosechas_bp.delete("/<int:id>")
@solo_admin
def eliminar(id):
    cosecha = db.get_or_404(Cosecha, id)
    siembra = cosecha.siembra
    db.session.delete(cosecha)
    if not Cosecha.query.filter_by(siembra_id=siembra.id).first():
        siembra.estado = "en_crecimiento"
    db.session.commit()
    return jsonify(mensaje="Cosecha eliminada")