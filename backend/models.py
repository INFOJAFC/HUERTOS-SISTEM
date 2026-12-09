from extensions import db

class Usuario(db.Model):
    __tablename__ = "usuarios"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False, unique=True)
    password_hash = db.Column(db.String(255), nullable=False)
    rol = db.Column(db.String(20), nullable=False, default="agricultor")

class Huerto(db.Model):
    __tablename__ = "huertos"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    ubicacion = db.Column(db.String(150), nullable=False)
    descripcion = db.Column(db.Text)

    def a_dict(self):
        return {"id": self.id, "nombre": self.nombre,
                "ubicacion": self.ubicacion, "descripcion": self.descripcion}

class Parcela(db.Model):
    __tablename__ = "parcelas"
    id = db.Column(db.Integer, primary_key=True)
    huerto_id = db.Column(db.Integer, db.ForeignKey("huertos.id"), nullable=False)
    codigo = db.Column(db.String(20), nullable=False)
    area_m2 = db.Column(db.Numeric(8, 2), nullable=False)

    def a_dict(self):
        return {"id": self.id, "huerto_id": self.huerto_id,
                "codigo": self.codigo, "area_m2": float(self.area_m2)}

class Cultivo(db.Model):
    __tablename__ = "cultivos"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(80), nullable=False, unique=True)
    tipo = db.Column(db.String(50), nullable=False)
    dias_cosecha = db.Column(db.Integer)

    def a_dict(self):
        return {"id": self.id, "nombre": self.nombre,
                "tipo": self.tipo, "dias_cosecha": self.dias_cosecha}
class Siembra(db.Model):
    __tablename__ = "siembras"
    id = db.Column(db.Integer, primary_key=True)
    parcela_id = db.Column(db.Integer, db.ForeignKey("parcelas.id"), nullable=False)
    cultivo_id = db.Column(db.Integer, db.ForeignKey("cultivos.id"), nullable=False)
    usuario_id = db.Column(db.Integer, db.ForeignKey("usuarios.id"))
    fecha_siembra = db.Column(db.Date, nullable=False)
    cantidad = db.Column(db.Numeric(10, 2), nullable=False)
    unidad = db.Column(db.String(20), nullable=False, default="plantas")
    estado = db.Column(db.String(20), nullable=False, default="sembrado")

    parcela = db.relationship("Parcela")
    cultivo = db.relationship("Cultivo")

    def a_dict(self):
        return {"id": self.id,
                "parcela_id": self.parcela_id, "parcela": self.parcela.codigo,
                "cultivo_id": self.cultivo_id, "cultivo": self.cultivo.nombre,
                "fecha_siembra": self.fecha_siembra.isoformat(),
                "cantidad": float(self.cantidad), "unidad": self.unidad,
                "estado": self.estado}

class Cosecha(db.Model):
    __tablename__ = "cosechas"
    id = db.Column(db.Integer, primary_key=True)
    siembra_id = db.Column(db.Integer, db.ForeignKey("siembras.id"), nullable=False)
    fecha_cosecha = db.Column(db.Date, nullable=False)
    cantidad_kg = db.Column(db.Numeric(10, 2), nullable=False)
    observaciones = db.Column(db.String(255))

    siembra = db.relationship("Siembra")

    def a_dict(self):
        return {"id": self.id, "siembra_id": self.siembra_id,
                "cultivo": self.siembra.cultivo.nombre,
                "parcela": self.siembra.parcela.codigo,
                "fecha_cosecha": self.fecha_cosecha.isoformat(),
                "cantidad_kg": float(self.cantidad_kg),
                "observaciones": self.observaciones}
