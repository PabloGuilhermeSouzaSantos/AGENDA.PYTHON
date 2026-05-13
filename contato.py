from rich import print
from rich.panel import Panel  
from abc import ABC, abstractmethod
import json


def validarContato(telefone):
    return len(telefone) == 11 and telefone.isdigit()

def validarEmail(email):
    return email.count('@') == 1

def validarNome(nome):
    return len(nome) >= 2 and nome.isalpha()



class Contato:
    def __init__(self, nome, email, telefone):
        self.nome = nome
        self.telefone = telefone
        self.email = email
    @abstractmethod
    def mostrar_info(self):
        pass

class Agenda:
    def __init__(self,nomes_da_agenda):
        self.nomes_da_agenda = nomes_da_agenda
        self.listaContatos = []
        self.arquivo_json = f"{nomes_da_agenda}.json"
        self.carregar_contatos()



    def adicionarContato(self, contato):
        if contato not in self.listaContatos:
            self.listaContatos.append(contato)
            self.salva_contatos()
        else:
            print(f' Esse contato já está na sua lista')

    def buscarContato(self, nome):
        for contato in self.listaContatos:
            if contato.nome == nome:
               print(Panel(f'[green]O CONTATO {contato.nome} FOI ENCONTRADO NA SUA LISTA!!![/]'
                     f'\nNome: {contato.nome}'
                     f'\ntelefone: {contato.telefone}'
                     f'\nemail: {contato.email}',title='Contato',width=55,height=7))


    def removerContato(self, nome):  # ← recebe o nome
        for contato in self.listaContatos:
            if contato.nome == nome:
                self.listaContatos.remove(contato)
                self.salva_contatos()
                print(f'[red]Contato {nome} removido com sucesso🗑️![/]')
            else:
                print('Esse contato já foi removido/N existe.')

    def mostrarContatos(self):
        if not self.listaContatos:
            print(Panel(f'[red]NÃO EXISTE NENHUM CONTATO NA SUA AGENDA[/]',title=f'Agenda do {self.nomes_da_agenda}',width=50,height=5))
            return

        for i, contato in enumerate(self.listaContatos, 1):
                      print(f'-'*30)
                      print(f'Agenda do {self.nomes_da_agenda}')
                      print(f'\nContato:{i}')
                      print(f'Nome: {contato.nome}'
                   f'\ntelefone: {contato.telefone}'
                  f'\nemail: {contato.email}')
                      print('-'*30)

        print(f'VOCÊ TEM CERCA DE {len(self.listaContatos)}  CONTATOS:')

    def salva_contatos(self):
        dados=[]
        for contato in self.listaContatos:
            dados.append({ 'nome': contato.nome,
                         'telefone': contato.telefone,
                         'email': contato.email,})
        with open (self.arquivo_json,'w',encoding='utf-8') as arquivo:
            json.dump(dados, arquivo, indent=4,ensure_ascii=False)
        print('[green]CONTATOS SAVED[/]')

    def carregar_contatos(self):
        try:
            with open(self.arquivo_json, "r") as arquivo:
                dados = json.load(arquivo)

            for item in dados:
                self.listaContatos.append(Contato(item["nome"], item["email"], item["telefone"]))

            print(f"[green]📂 {len(self.listaContatos)} contato(s) carregados![/]")
        except FileNotFoundError:
            print("[yellow]📭 Nenhum arquivo encontrado. Nova agenda criada![/]")







def main():
    nomes=input('Digite o nome da agenda da sua lista de contatos: ')
    minha_agenda = Agenda(nomes)



    while True:
       print('-'*30)
       print('1- Adicionar contato')
       print('2- Listar contatos')
       print('3- Remover contato')
       print('4- b.contatos')
       print('5- Sair')
       print('-'*30)


       opcao = int(input())

       if opcao == 1:
            while True:
             nome=input('Digite o nome do contato: ')
             if validarNome(nome):
                 break
             else:
                 if len(nome)==1:
                  print('Esse nome não se  qualifica para a agenda, devido por ter apenas uma letra. ')
                 else:
                  print('Esse nome está vazio, tente novamente.')

            while True:
             email=input('Digite o email do contato: ')
             if validarEmail(email):
                    break
             else:
                 print(f'Erro ao encontrar o email: {email}')

            while True:
             telefone=input('Digite o telefone do contato: ')
             if validarContato(telefone):
                 break
             else:
                 print('O telefone não tem 11 dígitos')


            minha_agenda.adicionarContato(Contato(nome,email,telefone))

       elif opcao == 2:
            minha_agenda.mostrarContatos()

       elif opcao == 3:
           p=input('Tem certeza que deseja remover o contato?:')
           if p == 'Não':
               minha_agenda.mostrarContatos()
           else:
            contato=input('Digite o nome do contato: ')
            minha_agenda.removerContato(contato)
       elif opcao == 4:
           contato=input('Digite o nome do contato: ')
           minha_agenda.buscarContato(contato)
       elif opcao == 5:
            rich.print('Obrigado por usar o programa')
            break

if __name__ == "__main__":
     main()
