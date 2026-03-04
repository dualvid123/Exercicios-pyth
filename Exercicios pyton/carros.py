# -*- coding: UTF-8 -*-
class Perfil(object):
    'Classe padrão para perfis de usuários'
 
    def __init__(self, nome, telefone, empresa):
        self.nome = nome
        self.telefone = telefone
        self.empresa = empresa
        self.__curtidas = 0
    def get_empresa (self):
        return self.__empresa 
    def set_nome(self, nova_empresa):
        self.__empresa = nova_empresa
    def curtir(self, nova_curtida):
        self.__curtidas += 1
 
    def obter_curtidas(self,curtida):
        return self.__curtidas