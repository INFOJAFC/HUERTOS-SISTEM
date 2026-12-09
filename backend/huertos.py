from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from extensions import db
from models import Huerto, Parcela
from permisos import solo_admin

huertos_bp = Blueprint("huertos", __name__, url_prefix="/api/huertos")

@huertos_bp.get("")
@jwt_required()
def listar():
    lista = Huerto.query.order_by(Huerto.id).all()
    return jsonify([h.a_dict() for h in lista])

@huertos_bp.post("")
@solo_admin
def crear():
    datos = request.get_json(silent=True) or {}
    nombre = str(datos.get("nombre", "")).strip()
    ubicacion = str(datos.get("ubicacion", "")).strip()
    if not nombre or not ubicacion:
        return jsonify(error="Nombre y ubicación son obligatorios"), 400

    huerto = Huerto(nombre=nombre, ubicacion=ubicacion,
                    descripcion=datos.get("descripcion"))
    db.session.add(huerto)
    db.session.commit()
    return jsonify(huerto.a_dict()), 201

@huertos_bp.put("/<int:id>")
@solo_admin
def editar(id):
    huerto = db.get_or_404(Huerto, id)
    datos = request.get_json(silent=True) or {}
    nombre = str(datos.get("nombre", "")).strip()
    ubicacion = str(datos.get("ubicacion", "")).strip()
    if not nombre or not ubicacion:
        return jsonify(error="Nombre y ubicación son obligatorios"), 400

    huerto.nombre = nombre
    huerto.ubicacion = ubicacion
    huerto.descripcion = datos.get("descripcion")
    db.session.commit()
    return jsonify(huerto.a_dict())

@huertos_bp.delete("/<int:id>")
@solo_admin
def eliminar(id):
    huerto = db.get_or_404(Huerto, id)
    if Parcela.query.filter_by(huerto_id=id).first():
        return jsonify(error="No se puede eliminar: tiene parcelas"), 409

    db.session.delete(huerto)
    db.session.commit()
    return jsonify(mensaje="Huerto eliminado")