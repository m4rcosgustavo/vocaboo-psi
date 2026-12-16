from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Trilha(db.Model):
    __tablename__ = 'trilhas'
    id_trilha = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nome_trilha = db.Column(db.String(100), nullable=False, unique=True)
    area_tecnica = db.Column(db.String(50), nullable=False)
    materiais = db.relationship('Material', backref='trilha', lazy=True)

class Material(db.Model):
    __tablename__ = 'materiais'
    id_material = db.Column(db.Integer, primary_key=True, autoincrement=True)
    titulo = db.Column(db.String(150), nullable=False)
    tipo_material = db.Column(db.String(30), nullable=False)
    tempo_estimado = db.Column(db.Integer, nullable=False)
    nivel = db.Column(db.String(20), nullable=False)
    id_trilha = db.Column(db.Integer, db.ForeignKey('trilhas.id_trilha'), nullable=False)