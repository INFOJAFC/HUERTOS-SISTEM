from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from extensions import db
from models import Parcela, Huerto,Siembra
from permisos import solo_admin

parcelas_bp = Blueprint("parcelas", __name__, url_prefix="/api/parcelas")

@parcelas_bp.get("")
@jwt_required()
def listar():
    return jsonify([p.a_dict() for p in Parcela.query.all()])

@parcelas_bp.post("")
@solo_admin
def crear():
    datos = request.get_json(silent=True) or {}
    try:
        huerto_id = int(datos.get("huerto_id"))
        area = float(datos.get("area_m2"))
    except (TypeError, ValueError):
        return jsonify(error="huerto_id y area_m2 deben ser números"), 400
    codigo = str(datos.get("codigo", "")).strip().upper()

    if not codigo or not 0 < area <= 999999:
        return jsonify(error="Código o área no válidos"), 400
    if not db.session.get(Huerto, huerto_id):
        return jsonify(error="Ese huerto no existe"), 404
    if Parcela.query.filter_by(huerto_id=huerto_id, codigo=codigo).first():
        return jsonify(error="Ese código ya existe en el huerto"), 409

    parcela = Parcela(huerto_id=huerto_id, codigo=codigo, area_m2=area)
    db.session.add(parcela)
    db.session.commit()
    return jsonify(parcela.a_dict()), 201

@parcelas_bp.put("/<int:id>")
@solo_admin
def editar(id):
    parcela = db.get_or_404(Parcela, id)
    datos = request.get_json(silent=True) or {}
    codigo = str(datos.get("codigo", "")).strip().upper()
    try:
        area = float(datos.get("area_m2"))
    except (TypeError, ValueError):
        return jsonify(error="area_m2 debe ser un número"), 400

    if not codigo or not 0 < area <= 999999:
        return jsonify(error="Código o área no válidos"), 400
    otra = Parcela.query.filter_by(huerto_id=parcela.huerto_id, codigo=codigo).first()
    if otra and otra.id != id:
        return jsonify(error="Ese código ya existe en el huerto"), 409

    parcela.codigo = codigo
    parcela.area_m2 = area
    db.session.commit()
    return jsonify(parcela.a_dict())

@parcelas_bp.delete("/<int:id>")
@solo_admin
def eliminar(id):
    parcela = db.get_or_404(Parcela, id)
    if Siembra.query.filter_by(parcela_id=id).first():
        return jsonify(error="No se puede eliminar: tiene siembras"), 409
    db.session.delete(parcela)
    db.session.commit()
    return jsonify(mensaje="Parcela eliminada")