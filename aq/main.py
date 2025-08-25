from database import db, Usuario, trabalho

db.connect()

db.create_tables([Usuario, trabalho])

# usuario = Usuario.create(nome = 'pedrao', email = 'teste@gmail.com', senha = '3214213')
# print('novo usuario', usuario.id, usuario.nome, usuario.email )

# Usuario.create(nome = 'João', email = 'joao@gmail.com', senha = '25')
# Usuario.create(nome = 'Maria', email = 'maria@hotmail.com', senha = '30')
# Usuario.create(nome = 'Pedro', email = 'pedro@yahoo.com', senha = '28')
# Usuario.create(nome = 'Ana', email = 'ana@outlook.com', senha = '22')
# Usuario.create(nome = 'Carlos', email = 'carlos@gmail.com', senha = '26')

# lista_usuarios = Usuario.select()
# print('lista')
# for i in lista_usuarios:
#     print('-', i.id, i.nome, i.email, i.senha)


# usuario1 = Usuario.get(Usuario.id == 2)
# print('usuario 1', usuario1.id, usuario1.nome)



# peloNome = Usuario.get(Usuario.nome == 'pedrao')
# print('usuario nome', peloNome.id, peloNome.nome)
# peloEmail = Usuario.get(Usuario.email == 'maria@hotmail.com')
# print('usuario email', peloEmail.id, peloEmail.nome)
# peloEmail.nome = 'henrique'
# peloEmail.save()
# print('usuario email', peloEmail.id, peloEmail.nome)


# print('tentando dup um email ')
# try:
#     usuDup = Usuario.create(nome = 'matehus', email = 'maria@hotmail.com', senha = 22)
# except:
#     print('ja tem ')



# maria = Usuario.get(Usuario.email == 'maria@hotmail.com')
# anuncio = trabalho.create(
#     usuario = maria,
#     titulo = 'video de banco',
#     descricao = 'to fznd uns corre pra conseguir pagar o agiota final do mes pede q eu faco',
#     preco = 900.0,)
# trabalho.create(usuario = maria, titulo = 'pintar casa', descricao = 'voiu pintar sua casa amn hj ou ontem', preco = 100.0)
# trabalho.create(usuario = maria, titulo = 'arrumar casa', descricao = 'voiu arrumar sua casa amn hj ou ontem', preco = 600.0)
# trabalho.create(usuario = maria, titulo = 'polir casa', descricao = 'voiu polir sua casa amn hj ou ontem', preco = 670.5)

# print('anuncios da maria')

# anunciosMaria = trabalho.select().join(Usuario).where(Usuario.email == 'maria@hotmail.com')
# for i in anunciosMaria:
#     print('-', i.id, i.titulo, i.preco, i.descricao)


# trabalho.delete().execute()
# print('APAGA TUDO ')