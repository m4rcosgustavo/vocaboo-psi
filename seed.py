from app import app, db
from models import Trilha, Material

with app.app_context():
    db.drop_all()
    db.create_all()

    t1 = Trilha(nome_trilha='Inglês Instrumental para TI', area_tecnica='Informática')
    t2 = Trilha(nome_trilha='Leitura de Manuais e Normas', area_tecnica='Eletrotécnica')
    t3 = Trilha(nome_trilha='Estratégias de Compreensão Textual', area_tecnica='Geral')
    db.session.add_all([t1, t2, t3])
    db.session.commit()

    materiais = [
        Material(titulo='Cognatos e Falsos Cognatos em Documentações', tipo_material='Texto Técnico', tempo_estimado=15, nivel='Básico', id_trilha=t1.id_trilha),
        Material(titulo='Glossário de Termos de Redes e Sistemas', tipo_material='Glossário', tempo_estimado=20, nivel='Intermediário', id_trilha=t1.id_trilha),
        Material(titulo='Interpretação de Datasheets e Segurança', tipo_material='Exercício', tempo_estimado=25, nivel='Técnico', id_trilha=t2.id_trilha),
        Material(titulo='Técnicas de Skimming e Scanning', tipo_material='Texto Técnico', tempo_estimado=10, nivel='Básico', id_trilha=t3.id_trilha),
    ]
    db.session.add_all(materiais)
    db.session.commit()
    print("Banco vocaboo.db criado e populado com sucesso!")