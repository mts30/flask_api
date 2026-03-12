from flask import Flask, jsonify, request

app = Flask(__name__)

livros = [
    {
        "id": 1,
        "Titulo": "Harry Potter e a Camara Secreta"

    },
    {
        "id": 2,
        "Titulo": "Harry Potter e o Calice de Fogo"
    },
    {
        "id": 3,
        "Titulo": "Harry Potter e as Relíquias da Morte: Parte 1"
    },
    {
        "id": 4,
        "Titulo": "Harry Potter e a Pedra Filosofal"
    },
    {
        "id": 5,
        "Titulo": "Harry Potter e o Prisioneiro de azkaban"
    },
    {
        "id": 6,
        "Titulo": "Harry Potter e a Ordem da Fênix"
    },
    {
        "id": 7,
        "Titulo": "Harry Potter e o Enigma do Príncipe"
    },
    {
        "id": 8,
        "Titulo": "O Senhor dos anais: a Sociedade do anel"
    },
    {
        "id": 9,
        "Titulo": "O Senhor dos anais: as Duas Torres"
    },
    {
        "id": 10,
        "Titulo": "O Senhor dos anais: O Retorno do Rei"
    },
    {
        "id": 11,
        "Titulo": "O Hobbit"
    },
    {
        "id": 12,
        "Titulo": "Percy Jackson e o Ladrão de Raios"
    },
    {
        "id": 13,
        "Titulo": "Percy Jackson e o Mar de Monstros"
    },
    {
        "id": 14,
        "Titulo": "Percy Jackson e a Maldição do Titã"
    },
    {
        "id": 15,
        "Titulo": "Percy Jackson e a Batalha do Labirinto"
    }
]

@app.route("/")
def home():
    return "Bem-Vindo!"

@app.route("/livros",methods=['GET'])
def obter_livros():
    return jsonify(livros)

@app.route("/livros/<int:id>")
def obter_livro_por_id(id):
    for livro in livros:
        if livro.get("id") == id:
            return jsonify(livro)

@app.route("/livros", methods=["POST"])
def incluir_novo_livro():
    novo_livro = request.get_json()
    livros.append(novo_livro)

    return jsonify(livros)

@app.route("/livros/<int:id>",methods=["PUT"])
def editar_livro_id(id):
    livro_alterado = request.get_json()
    for indice, livro in enumerate(livros):
        if livro.get('id') == id:
            livros[indice].update(livro_alterado)
            return jsonify(livros[indice])

@app.route("/livros/<int:id>", methods=["DELETE"])
def excluir_livro(id):
    for indice, id, livro in enumerate(livros):
        if livro.get('id') == id:
            del livros[indice]
    
    return jsonify(livros)

app.run(port=5000, host='localhost', debug=True)