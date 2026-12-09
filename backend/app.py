from flask import Flask, jsonify
from flask_cors import CORS
from config import Config
from extensions import db, jwt
from auth import auth
from huertos import huertos_bp
from parcelas import parcelas_bp
from cultivos import cultivos_bp
from siembras import siembras_bp
from cosechas import cosechas_bp
from reportes import reportes_bp

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)
jwt.init_app(app)
CORS(app)

app.register_blueprint(auth)
app.register_blueprint(huertos_bp)
app.register_blueprint(parcelas_bp)
app.register_blueprint(cultivos_bp)
app.register_blueprint(siembras_bp)
app.register_blueprint(cosechas_bp)
app.register_blueprint(reportes_bp)

if __name__ == "__main__":
    app.run(debug=True)