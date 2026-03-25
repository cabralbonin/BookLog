from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt

db = SQLAlchemy()
bcrypt = Bcrypt()

class Usuario(db.Model):
    __tablename__ = 'Usuario'
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    username = db.Column(db.String(50), unique=True, nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    senha = db.Column(db.String(255), nullable=False)
    biografia = db.Column(db.Text)
    foto_perfil = db.Column(db.String(255))
    seguidores = db.Column(db.Integer, default=0)
    seguindo = db.Column(db.Integer, default=0)
    favoritos = db.relationship('Livro', secondary='favoritos', back_populates='usuarios_favoritar')


# Modelo para livros
class Livro(db.Model):
    __tablename__ = 'Livro'
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)
    autor = db.Column(db.String(100), nullable=False)
    isbn = db.Column(db.String(13), unique=True, nullable=False)
    genero = db.Column(db.String(50))
    sinopse = db.Column(db.Text)
    idioma = db.Column(db.String(50))
    editora = db.Column(db.String(100))
    num_paginas = db.Column(db.Integer)
    media_avaliacao = db.Column(db.Float, default=0.0)


# Modelo para avaliações
class Avaliacao(db.Model):
    __tablename__ = 'Avaliacao'
    id = db.Column(db.Integer, primary_key=True)
    id_usuario = db.Column(db.Integer, db.ForeignKey('Usuario.id'))
    id_livro = db.Column(db.Integer, db.ForeignKey('Livro.id'))
    nota = db.Column(db.Integer, nullable=False)
    comentario = db.Column(db.Text)
    data_avaliacao = db.Column(db.DateTime, default=db.func.current_timestamp())
