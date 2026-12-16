from flask import Blueprint, render_template, request, redirect, url_for, flash
from models import db, Trilha
from services.validacoes import validar_dados_trilha

trilhas_bp = Blueprint('trilhas', __name__, url_prefix='/trilhas')

@trilhas_bp.route('/')
def listar():
    trilhas = Trilha.query.all()
    return render_template('trilhas/listar.html', trilhas=trilhas)

@trilhas_bp.route('/nova', methods=['POST'])
def criar():
    ok, resultado = validar_dados_trilha(request.form)
    if not ok:
        flash(resultado, 'danger')
    else:
        db.session.add(Trilha(**resultado))
        db.session.commit()
        flash('Trilha cadastrada com sucesso!', 'success')
    return redirect(url_for('trilhas.listar'))