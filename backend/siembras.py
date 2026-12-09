from datetime import date
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from extensions import db
from models import Siembra, Parcela, Cultivo,Cosecha
from permisos import solo_admin

siembras_bp = Blueprint("siembras", __name__, url_prefix="/api/siembras")

@siembras_bp.get("")
@jwt_required()
def listar():
    lista = Siembra.query.order_by(Siembra.fecha_siembra.desc()).all()
    return jsonify([s.a_dict() for s in lista])

@siembras_bp.post("")
@jwt_required()
def crear():
    datos = request.get_json(silent=True) or {}
    try:
        parcela_id = int(datos.get("parcela_id"))
        cultivo_id = int(datos.get("cultivo_id"))
        cantidad = float(datos.get("cantidad"))
        fecha = date.fromisoformat(str(datos.get("fecha_siembra")))
    except (TypeError, ValueError):
        return jsonify(error="Revisa los números y la fecha (AAAA-MM-DD)"), 400

    if not 0 < cantidad <= 99999999 or fecha > date.today():
        return jsonify(error="Cantidad o fecha no válidas"), 400
    if not db.session.get(Parcela, parcela_id) or not db.session.get(Cultivo, cultivo_id):
        return jsonify(error="La parcela o el cultivo no existe"), 404

    siembra = Siembra(parcela_id=parcela_id, cultivo_id=cultivo_id,
                      usuario_id=int(get_jwt_identity()),
                      fecha_siembra=fecha, cantidad=cantidad,
                      unidad=str(datos.get("unidad", "plantas"))[:20])
    db.session.add(siembra)
    db.session.commit()
    return jsonify(siembra.a_dict()), 201

@siembras_bp.patch("/<int:id>/estado")
@jwt_required()
def cambiar_estado(id):
    siembra = db.get_or_404(Siembra, id)
    nuevo = (request.get_json(silent=True) or {}).get("estado")

    if siembra.estado != "sembrado" or nuevo != "en_crecimiento":
        return jsonify(error="Solo se puede pasar de sembrado a en_crecimiento"), 400

    siembra.estado = nuevo
    db.session.commit()
    return jsonify(siembra.a_dict())

@siembras_bp.put("/<int:id>")
@jwt_required()
def editar(id):
    siembra = db.get_or_404(Siembra, id)
    datos = request.get_json(silent=True) or {}
    try:
        parcela_id = int(datos.get("parcela_id"))
        cultivo_id = int(datos.get("cultivo_id"))
        cantidad = float(datos.get("cantidad"))
        fecha = date.fromisoformat(str(datos.get("fecha_siembra")))
    except (TypeError, ValueError):
        return jsonify(error="Revisa los números y la fecha"), 400

    if not 0 < cantidad <= 99999999 or fecha > date.today():
        return jsonify(error="Cantidad o fecha no válidas"), 400
    if not db.session.get(Parcela, parcela_id) or not db.session.get(Cultivo, cultivo_id):
        return jsonify(error="La parcela o el cultivo no existe"), 404
    if Cosecha.query.filter(Cosecha.siembra_id == id, Cosecha.fecha_cosecha < fecha).first():
        return jsonify(error="Hay cosechas anteriores a esa fecha"), 400

    siembra.parcela_id = parcela_id
    siembra.cultivo_id = cultivo_id
    siembra.cantidad = cantidad
    siembra.fecha_siembra = fecha
    siembra.unidad = str(datos.get("unidad", siembra.unidad))[:20]
    db.session.commit()
    return jsonify(siembra.a_dict())

@siembras_bp.delete("/<int:id>")
@solo_admin
def eliminar(id):
    siembra = db.get_or_404(Siembra, id)
    if Cosecha.query.filter_by(siembra_id=id).first():
        return jsonify(error="No se puede eliminar: tiene cosechas"), 409
    db.session.delete(siembra)
    db.session.commit()
    return jsonify(mensaje="Siembra eliminada")