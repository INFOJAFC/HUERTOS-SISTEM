from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from werkzeug.security import generate_password_hash, check_password_hash
from extensions import db
from models import Usuario

auth = Blueprint("auth", __name__, url_prefix="/api/auth")

@auth.post("/registro")
def registro():
    datos = request.get_json(silent=True) or {}
    nombre = str(datos.get("nombre", "")).strip()
    email = str(datos.get("email", "")).strip().lower()
    password = str(datos.get("password", ""))

    if not nombre or not email or len(password) < 6:
        return jsonify(error="Completa los datos (contraseña de 6 caracteres o más)"), 400
    if Usuario.query.filter_by(email=email).first():
        return jsonify(error="Ese correo ya está registrado"), 409

    usuario = Usuario(nombre=nombre, email=email,
                      password_hash=generate_password_hash(password))
    db.session.add(usuario)
    db.session.commit()
    return jsonify(mensaje="Usuario creado"), 201

@auth.post("/login")
def login():
    datos = request.get_json(silent=True) or {}
    email = str(datos.get("email", "")).strip().lower()
    usuario = Usuario.query.filter_by(email=email).first()

    if not usuario or not check_password_hash(usuario.password_hash, str(datos.get("password", ""))):
        return jsonify(error="Correo o contraseña incorrectos"), 401

    token = create_access_token(identity=str(usuario.id),
                                additional_claims={"rol": usuario.rol})
    return jsonify(token=token, nombre=usuario.nombre, rol=usuario.rol)

@auth.get("/perfil")
@jwt_required()
def perfil():
    usuario = db.session.get(Usuario, int(get_jwt_identity()))
    return jsonify(id=usuario.id, nombre=usuario.nombre, email=usuario.email, rol=usuario.rol)