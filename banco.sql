-- Criação da tabela Usuário
CREATE TABLE Usuario (
    IdUsuario SERIAL PRIMARY KEY,
    Nome VARCHAR(100) NOT NULL,
    Username VARCHAR(50) UNIQUE NOT NULL,
    Email VARCHAR(100) UNIQUE NOT NULL,
    Senha VARCHAR(255) NOT NULL,
    Biografia TEXT,
    FotoPerfil VARCHAR(255),
    Seguidores INT DEFAULT 0,
    Seguindo INT DEFAULT 0
);

-- Criação da tabela Livro
CREATE TABLE Livro (
    IdLivro SERIAL PRIMARY KEY,
    Titulo VARCHAR(200) NOT NULL,
    Autor VARCHAR(100) NOT NULL,
    ISBN VARCHAR(13) UNIQUE NOT NULL,
    Genero VARCHAR(50),
    Sinopse TEXT,
    Idioma VARCHAR(50),
    Editora VARCHAR(100),
    NumPaginas INT,
    MediaAvaliacao FLOAT DEFAULT 0
);

-- Criação da tabela Avaliação
CREATE TABLE Avaliacao (
    IdAvaliacao SERIAL PRIMARY KEY,
    IdUsuario INT REFERENCES Usuario(IdUsuario),
    IdLivro INT REFERENCES Livro(IdLivro),
    Nota INT CHECK (Nota BETWEEN 0 AND 5),
    Comentario TEXT,
    DataAvaliacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Relacionamento entre usuários (seguidores)
CREATE TABLE Relacionamento (
    IdSeguidor INT REFERENCES Usuario(IdUsuario),
    IdSeguindo INT REFERENCES Usuario(IdUsuario),
    PRIMARY KEY (IdSeguidor, IdSeguindo)
);

-- Índices para melhorar as buscas
CREATE INDEX idx_livro_titulo ON Livro (Titulo);
CREATE INDEX idx_usuario_username ON Usuario (Username);
