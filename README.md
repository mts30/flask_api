# Criando uma API do zero utilizando a biblioteca Flask

Esse código cria uma API web simples usando Flask para gerenciar uma coleção de livros. Os livros ficam armazenados em memória em uma lista de dicionários, funcionando como um banco de dados temporário.

A aplicação permite realizar operações básicas sobre esses livros:
  - listar todos os livros cadastrados,
  - buscar um livro específico pelo seu id,
  - adicionar novos livros à lista,
  - editar informações de um livro existente e excluir um livro.

Essas operações são feitas através de requisições HTTP, seguindo o padrão de uma API REST.

Os dados trocados entre o cliente e o servidor são enviados e recebidos em formato JSON. Ao final do código, o servidor Flask é iniciado em modo de desenvolvimento, permitindo acessar e testar a API localmente.
