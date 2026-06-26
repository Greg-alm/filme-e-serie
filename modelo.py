#Filmes e series tem as seguintes caracteristicas:

#fimes: nome, ano, duração, curtir
#series:nome, ano, temporadas, curtir

class filme:
    def __init__(self, nome, ano, duracao, avaliacao):
        self.__nome = nome.title()
        self.ano = ano
        self.duracao = duracao
        self.__curtir = 0


    @property
    def valor_curtir(self):
        return self.__curtir 

    @property
    def valor_nome(self):
        return self.__nome


    def curtida(self):
        self.curtir += 1




#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


class series:
    def __init__(self, nome, ano, temporadas, avaliacao):
        self.__nome = nome.title()
        self.ano = ano
        self.temporadas = temporadas
        self.__curtir = 0


    @property
    def valor_curtir(self):
        return self.__curtir 

    @property
    def valor_nome(self):
        return self.__nome

    def curtida(self):
        self.curtir += 1

goodDoctor = series("godDoctor",2017, 7)
goodDoctor.curtida()
print(f"Nome: {goodDoctor.nome} - Ano: {goodDoctor.ano} - Temporada: {goodDoctor.temporadas} - Curtida {series.curtida}")

avatar = filme("nome", 2009, 177)
print(avatar.nome)

