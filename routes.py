from sqlalchemy.exc import IntegrityError
from flask import Blueprint, request, jsonify
from models import db, Usuario, Livro, Avaliacao

bp = Blueprint('routes', __name__)

@bp.route('/register', methods=['POST'])
def register():
    data = request.json
    user = Usuario(
        nome=data['nome'],
        username=data['username'],
        email=data['email']
    )
    user.hash_senha(data['senha'])
    db.session.add(user)
    db.session.commit()
    return jsonify({'message': 'Usuário registrado com sucesso!'}), 201

@bp.route('/login', methods=['POST'])
def login():
    data = request.json
    user = Usuario.query.filter_by(email=data['email']).first()
    if user and user.verificar_senha(data['senha']):
        return jsonify({'message': 'Login bem-sucedido!', 'user_id': user.id}), 200
    return jsonify({'message': 'Credenciais inválidas.'}), 401


@bp.route('/avaliar', methods=['POST'])
def avaliar_livro():
    """
    Endpoint para um usuário avaliar um livro.
    """
    data = request.json
    avaliacao = Avaliacao(
        id_usuario=data['id_usuario'],
        id_livro=data['id_livro'],
        nota=data['nota'],
        comentario=data.get('comentario', '')  # Comentário é opcional
    )
    db.session.add(avaliacao)

    # Atualizar média de avaliação do livro
    livro = Livro.query.get(data['id_livro'])
    if livro:
        total_avaliacoes = Avaliacao.query.filter_by(id_livro=data['id_livro']).count()
        soma_notas = db.session.query(db.func.sum(Avaliacao.nota)).filter_by(id_livro=data['id_livro']).scalar()
        livro.media_avaliacao = soma_notas / total_avaliacoes
        db.session.commit()

    return jsonify({'message': 'Avaliação adicionada com sucesso!'}), 201


@bp.route('/perfil/<int:id_usuario>', methods=['GET'])
def visualizar_perfil(id_usuario):
    """
    Endpoint para visualizar o perfil de um usuário.
    """
    usuario = Usuario.query.get(id_usuario)
    if not usuario:
        return jsonify({'message': 'Usuário não encontrado.'}), 404

    avaliacoes = Avaliacao.query.filter_by(id_usuario=id_usuario).all()
    avaliacoes_data = [
        {
            'id_livro': avaliacao.id_livro,
            'nota': avaliacao.nota,
            'comentario': avaliacao.comentario,
            'data_avaliacao': avaliacao.data_avaliacao.strftime('%Y-%m-%d %H:%M:%S')
        }
        for avaliacao in avaliacoes
    ]

    perfil_data = {
        'nome': usuario.nome,
        'username': usuario.username,
        'email': usuario.email,
        'biografia': usuario.biografia,
        'foto_perfil': usuario.foto_perfil,
        'seguidores': usuario.seguidores,
        'seguindo': usuario.seguindo,
        'avaliacoes': avaliacoes_data
    }
    return jsonify(perfil_data), 200

# Favoritar Livro
@bp.route('/favoritar', methods=['POST'])
def favoritar_livro():
    """
    Endpoint para um usuário favoritar um livro.
    """
    data = request.json
    usuario = Usuario.query.get(data['id_usuario'])
    livro = Livro.query.get(data['id_livro'])

    if not usuario or not livro:
        return jsonify({'message': 'Usuário ou Livro não encontrado.'}), 404

    # Adicionar livro aos favoritos do usuário (simulado com lista ou mapeamento)
    if 'favoritos' not in dir(usuario):
        usuario.favoritos = []
    usuario.favoritos.append(livro.id)
    db.session.commit()

    return jsonify({'message': 'Livro favoritado com sucesso!'}), 201


# Seguir Usuário
@bp.route('/seguir', methods=['POST'])
def seguir_usuario():
    """
    Endpoint para um usuário seguir outro.
    """
    data = request.json
    seguidor = Usuario.query.get(data['id_seguidor'])
    seguindo = Usuario.query.get(data['id_seguindo'])

    if not seguidor or not seguindo:
        return jsonify({'message': 'Usuário não encontrado.'}), 404

    try:
        relacao = Relacionamento(id_seguidor=seguidor.id, id_seguindo=seguindo.id)
        db.session.add(relacao)

        # Atualizar contadores
        seguidor.seguindo += 1
        seguindo.seguidores += 1
        db.session.commit()
    except IntegrityError:
        return jsonify({'message': 'Você já está seguindo este usuário.'}), 400

    return jsonify({'message': 'Agora você está seguindo este usuário!'}), 201


# Buscar Livros
@bp.route('/buscar/livros', methods=['GET'])
def buscar_livros():
    """
    Endpoint para buscar livros por título, autor ou gênero.
    """
    query = request.args.get('q', '')
    livros = Livro.query.filter(
        (Livro.titulo.ilike(f'%{query}%')) |
        (Livro.autor.ilike(f'%{query}%')) |
        (Livro.genero.ilike(f'%{query}%'))
    ).all()

    if not livros:
        return jsonify({'message': 'Nenhum livro encontrado.'}), 404

    livros_data = [
        {
            'id': livro.id,
            'titulo': livro.titulo,
            'autor': livro.autor,
            'genero': livro.genero,
            'media_avaliacao': livro.media_avaliacao
        } for livro in livros
    ]

    return jsonify({'livros': livros_data}), 200
