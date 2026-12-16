from models import Trilha

def validar_dados_trilha(form):
    nome = form.get('nome_trilha', '').strip()
    area = form.get('area_tecnica', '').strip()

    if not nome or not area:
        return False, "Erro: Preencha o nome da trilha e a área técnica (não use apenas espaços)."

    if Trilha.query.filter(Trilha.nome_trilha.ilike(nome)).first():
        return False, "Regra de Negócio (RN02): Já existe uma trilha com esse nome."

    return True, {'nome_trilha': nome, 'area_tecnica': area}

def validar_dados_material(form):
    titulo = form.get('titulo', '').strip()
    tipo = form.get('tipo_material', '').strip()
    nivel = form.get('nivel', '').strip()
    tempo_str = form.get('tempo_estimado', '').strip()
    trilha_str = form.get('id_trilha', '').strip()

    if not titulo or not tipo or not nivel:
        return False, "Erro: Todos os campos são obrigatórios (não envie apenas espaços)."

    try:
        tempo = int(tempo_str)
    except ValueError:
        return False, "Erro de formato: O tempo estimado deve ser um número inteiro (ex: 15)."

    if tempo <= 0:
        return False, "Regra de Negócio (RN03): O tempo estimado deve ser maior que zero."

    if not trilha_str.isdigit() or not Trilha.query.get(int(trilha_str)):
        return False, "Regra de Negócio (RN01): Selecione uma trilha válida."

    return True, {
        'titulo': titulo,
        'tipo_material': tipo,
        'tempo_estimado': tempo,
        'nivel': nivel,
        'id_trilha': int(trilha_str)
    }