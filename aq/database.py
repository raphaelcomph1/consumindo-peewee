from peewee import *

db = SqliteDatabase('freelance.db')

class Usuario(Model):
    nome = CharField()
    email = CharField(unique=1)
    senha = CharField()

    class Meta:
        database = db

class trabalho(Model):
    usuario = ForeignKeyField(Usuario, backref='usuarios')
    titulo = CharField()
    descricao = TextField()
    preco = DecimalField()
    class Meta:
        database = db

