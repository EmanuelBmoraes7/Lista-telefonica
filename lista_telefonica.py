from array_list import ArrayList


class Contato:
    def __init__(self, nome: str, telefone: str):
        self.nome = nome
        self.telefone = telefone

    def __str__(self):
        return f"Nome: {self.nome:<25} | Telefone: {self.telefone}"


class ListaTelefonica:
    def __init__(self):
        self.contatos = ArrayList()

    def adicionar(self, nome: str, telefone: str):
        contato = Contato(nome, telefone)
        self.contatos.add(contato)
        print(f"Contato '{nome}' adicionado com sucesso.")

    def buscar_por_nome(self, nome: str):
        resultados = []
        for i in range(self.contatos.size()):
            contato = self.contatos.get(i)
            if nome.lower() in contato.nome.lower():
                resultados.append((i, contato))
        return resultados

    def remover_por_nome(self, nome: str):
        resultados = self.buscar_por_nome(nome)
        if not resultados:
            print(f"Nenhum contato encontrado com o nome '{nome}'.")
            return
        if len(resultados) == 1:
            posicao, contato = resultados[0]
            self.contatos.removeAt(posicao)
            print(f"Contato '{contato.nome}' removido com sucesso.")
        else:
            print("Múltiplos contatos encontrados:")
            for idx, (posicao, contato) in enumerate(resultados):
                print(f"  [{idx}] {contato}")
            escolha = int(input("Escolha o número do contato a remover: "))
            posicao, contato = resultados[escolha]
            self.contatos.removeAt(posicao)
            print(f"Contato '{contato.nome}' removido com sucesso.")

    def atualizar_telefone(self, nome: str, novo_telefone: str):
        resultados = self.buscar_por_nome(nome)
        if not resultados:
            print(f"Nenhum contato encontrado com o nome '{nome}'.")
            return
        posicao, contato = resultados[0]
        contato.telefone = novo_telefone
        print(f"Telefone de '{contato.nome}' atualizado para {novo_telefone}.")

    def listar_todos(self):
        if self.contatos.size() == 0:
            print("A lista telefônica está vazia.")
            return
        print("\n" + "=" * 45)
        print("          LISTA TELEFÔNICA")
        print("=" * 45)
        for i in range(self.contatos.size()):
            print(f"  {i + 1}. {self.contatos.get(i)}")
        print("=" * 45)
        print(f"  Total de contatos: {self.contatos.size()}")
        print("=" * 45 + "\n")

    def tamanho(self):
        return self.contatos.size()


def menu():
    lista = ListaTelefonica()

    lista.adicionar("Ana Clara Silva", "(11) 99876-5432")
    lista.adicionar("Bruno Oliveira", "(21) 98765-4321")
    lista.adicionar("Carlos Mendes", "(31) 97654-3210")
    lista.adicionar("Diana Costa", "(41) 96543-2109")
    lista.adicionar("Eduardo Santos", "(51) 95432-1098")

    while True:
        print("\n===== MENU =====")
        print("1. Listar todos os contatos")
        print("2. Adicionar contato")
        print("3. Buscar contato por nome")
        print("4. Remover contato por nome")
        print("5. Atualizar telefone")
        print("0. Sair")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            lista.listar_todos()
        elif opcao == "2":
            nome = input("Nome: ").strip()
            telefone = input("Telefone: ").strip()
            lista.adicionar(nome, telefone)
        elif opcao == "3":
            nome = input("Nome a buscar: ").strip()
            resultados = lista.buscar_por_nome(nome)
            if resultados:
                print(f"\n{len(resultados)} resultado(s) encontrado(s):")
                for _, contato in resultados:
                    print(f"  {contato}")
            else:
                print("Nenhum contato encontrado.")
        elif opcao == "4":
            nome = input("Nome a remover: ").strip()
            lista.remover_por_nome(nome)
        elif opcao == "5":
            nome = input("Nome do contato: ").strip()
            novo_tel = input("Novo telefone: ").strip()
            lista.atualizar_telefone(nome, novo_tel)
        elif opcao == "0":
            print("Encerrando...")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    menu()