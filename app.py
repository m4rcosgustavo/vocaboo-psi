from flask import Flask, render_template
from models import db, Trilha, Material
from routes.trilhas_routes import trilhas_bp
from routes.materiais_routes import materiais_bp

app = Flask(__name__)
app.config['SECRET_KEY'] = 'vocaboo-ifrn-2026'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///vocaboo.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
app.register_blueprint(trilhas_bp)
app.register_blueprint(materiais_bp)

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    return render_template(
        'index.html',
        total_trilhas=Trilha.query.count(),
        total_materiais=Material.query.count(),
        trilhas_destaque=Trilha.query.limit(3).all()
    )

if __name__ == '__main__':
    app.run(debug=True)