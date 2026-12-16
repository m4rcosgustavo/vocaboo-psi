from flask import Blueprint, render_template, request, redirect, url_for, flash
from sqlalchemy import func
from models import db, Material, Trilha
from services.validacoes import validar_dados_material

materiais_bp = Blueprint('materiais', __name__, url_prefix='/materiais')

@materiais_bp.route('/')
def listar():
    busca = request.args.get('busca', '').strip()
    filtro_trilha = request.args.get('trilha_id', '').strip()

    query = Material.query.join(Trilha)
    if busca:
        query = query.filter(Material.titulo.ilike(f'%{busca}%'))
    if filtro_trilha.isdigit():
        query = query.filter(Material.id_trilha == int(filtro_trilha))

    materiais = query.all()
    trilhas = Trilha.query.all()

    resumo = (
        db.session.query(
            Trilha.nome_trilha,
            Trilha.area_tecnica,
            func.count(Material.id_material).label('quantidade_materiais'),
            func.coalesce(func.sum(Material.tempo_estimado), 0).label('carga_horaria')
        )
        .outerjoin(Material)
        .group_by(Trilha.id_trilha)
        .all()
    )

    return render_template('materiais/listar.html', materiais=materiais, trilhas=trilhas, resumo=resumo, busca=busca, filtro_trilha=filtro_trilha)

@materiais_bp.route('/novo', methods=['GET', 'POST'])
def criar():
    trilhas = Trilha.query.all()
    if request.method == 'POST':
        ok, resultado = validar_dados_material(request.form)
        if not ok:
            flash(resultado, 'danger')
            return render_template('materiais/form.html', trilhas=trilhas, dados=request.form, acao='Novo')

        db.session.add(Material(**resultado))
        db.session.commit()
        flash('Material cadastrado com sucesso!', 'success')
        return redirect(url_for('materiais.listar'))

    return render_template('materiais/form.html', trilhas=trilhas, dados={}, acao='Novo')

@materiais_bp.route('/editar/<int:id_material>', methods=['GET', 'POST'])
def editar(id_material):
    material = Material.query.get_or_404(id_material)
    trilhas = Trilha.query.all()

    if request.method == 'POST':
        ok, resultado = validar_dados_material(request.form)
        if not ok:
            flash(resultado, 'danger')
            return render_template('materiais/form.html', trilhas=trilhas, dados=request.form, acao='Editar')

        for campo, valor in resultado.items():
            setattr(material, campo, valor)

        db.session.commit()
        flash('Material atualizado com sucesso!', 'success')
        return redirect(url_for('materiais.listar'))

    return render_template('materiais/form.html', trilhas=trilhas, dados=material, acao='Editar')

@materiais_bp.route('/excluir/<int:id_material>', methods=['POST'])
def excluir(id_material):
    material = Material.query.get_or_404(id_material)
    db.session.delete(material)
    db.session.commit()
    flash('Material excluído.', 'info')
    return redirect(url_for('materiais.listar'))