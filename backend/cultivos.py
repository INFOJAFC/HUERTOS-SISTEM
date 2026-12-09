from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from extensions import db
from models import Cultivo,Siembra
from permisos import solo_admin

cultivos_bp = Blueprint("cultivos", __name__, url_prefix="/api/cultivos")

@cultivos_bp.get("")
@jwt_required()
def listar():
    return jsonify([c.a_dict() for c in Cultivo.query.all()])

@cultivos_bp.post("")
@solo_admin
def crear():
    datos = request.get_json(silent=True) or {}
    nombre = str(datos.get("nombre", "")).strip()
    tipo = str(datos.get("tipo", "")).strip()
    if not nombre or not tipo:
        return jsonify(error="Nombre y tipo son obligatorios"), 400
    if Cultivo.query.filter_by(nombre=nombre).first():
        return jsonify(error="Ese cultivo ya existe"), 409

    cultivo = Cultivo(nombre=nombre, tipo=tipo,
                      dias_cosecha=datos.get("dias_cosecha"))
    db.session.add(cultivo)
    db.session.commit()
    return jsonify(cultivo.a_dict()), 201

@cultivos_bp.put("/<int:id>")
@solo_admin
def editar(id):
    cultivo = db.get_or_404(Cultivo, id)
    datos = request.get_json(silent=True) or {}
    nombre = str(datos.get("nombre", "")).strip()
    tipo = str(datos.get("tipo", "")).strip()
    if not nombre or not tipo:
        return jsonify(error="Nombre y tipo son obligatorios"), 400
    otro = Cultivo.query.filter_by(nombre=nombre).first()
    if otro and otro.id != id:
        return jsonify(error="Ese cultivo ya existe"), 409

    cultivo.nombre = nombre
    cultivo.tipo = tipo
    cultivo.dias_cosecha = datos.get("dias_cosecha")
    db.session.commit()
    return jsonify(cultivo.a_dict())

@cultivos_bp.delete("/<int:id>")
@solo_admin
def eliminar(id):
    cultivo = db.get_or_404(Cultivo, id)
    if Siembra.query.filter_by(cultivo_id=id).first():
        return jsonify(error="No se puede eliminar: tiene siembras"), 409
    db.session.delete(cultivo)
    db.session.commit()
    return jsonify(mensaje="Cultivo eliminado")