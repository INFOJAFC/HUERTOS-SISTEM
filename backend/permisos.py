from functools import wraps
from flask import jsonify
from flask_jwt_extended import jwt_required, get_jwt

def solo_admin(funcion):
    @wraps(funcion)
    @jwt_required()
    def revisar(*args, **kwargs):
        if get_jwt().get("rol") != "admin":
            return jsonify(error="Solo el administrador puede hacer esto"), 403
        return funcion(*args, **kwargs)
    return revisar