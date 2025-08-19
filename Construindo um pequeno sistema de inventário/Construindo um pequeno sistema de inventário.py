import os
import sys

# Etapa 1: Classes de Produto (Herança)
class Produto:
    def __init__(self, id, nome, preco):
        self.__id = id
        self.__nome = nome
        self.__preco = preco
    
    @property
    def id(self):
        return self.__id
    
    @property
    def nome(self):
        return self.__nome
    
    @property
    def preco(self):
        return self.__preco
    
    def __str__(self):
        return f"ID: {self.__id} | {self.__nome} - R${self.__preco:.2f}"

class Eletronico(Produto):
    def __init__(self, id, nome, preco, garantia_meses):
        super().__init__(id, nome, preco)
        self.__garantia_meses = garantia_meses
    
    @property
    def garantia_meses(self):
        return self.__garantia_meses
    
    def __str__(self):
        return f"ID: {self.id} | {self.nome} - R${self.preco:.2f} - Garantia: {self.__garantia_meses} meses"

class Comida(Produto):
    def __init__(self, id, nome, preco, data_validade):
        super().__init__(id, nome, preco)
        self.__data_validade = data_validade
    
    @property
    def data_validade(self):
        return self.__data_validade
    
    def __str__(self):
        return f"ID: {self.id} | {self.nome} - R${self.preco:.2f} - Validade: {self.__data_validade}"

# Etapa 2: Exceção Personalizada
class ProductNotFoundError(Exception):
    def __init__(self, id_produto=None, nome_produto=None):
        if id_produto:
            self.mensagem = f"Erro: Produto com ID '{id_produto}' não encontrado no inventário."
        elif nome_produto:
            self.mensagem = f"Erro: Produto '{nome_produto}' não encontrado no inventário."
        super().__init__(self.mensagem)

# Etapa 3: Classe de Inventário (Composição e Coleções)
class Inventario:
    def __init__(self):
        self.__produtos = []
        self.__proximo_id = 1
    
    def __gerar_id(self):
        id_atual = self.__proximo_id
        self.__proximo_id += 1
        return id_atual
    
    def add_product(self, produto):
        # Verificar se já existe produto com o mesmo nome
        for p in self.__produtos:
            if p.nome.lower() == produto.nome.lower():
                print(f"Aviso: Já existe um produto com o nome '{produto.nome}'.")
                confirmacao = input("Deseja adicionar mesmo assim? (s/n): ")
                if confirmacao.lower() != 's':
                    print("Operação cancelada.")
                    return
        
        self.__produtos.append(produto)
        print(f"Produto '{produto.nome}' (ID: {produto.id}) adicionado com sucesso!")
    
    def remove_product(self, id_produto=None, nome_produto=None):
        if id_produto:
            for produto in self.__produtos:
                if produto.id == id_produto:
                    self.__produtos.remove(produto)
                    print(f"Produto '{produto.nome}' (ID: {produto.id}) removido com sucesso!")
                    return
            raise ProductNotFoundError(id_produto=id_produto)
        elif nome_produto:
            for produto in self.__produtos:
                if produto.nome.lower() == nome_produto.lower():
                    self.__produtos.remove(produto)
                    print(f"Produto '{produto.nome}' (ID: {produto.id}) removido com sucesso!")
                    return
            raise ProductNotFoundError(nome_produto=nome_produto)
        else:
            raise ValueError("É necessário fornecer um ID ou nome do produto para remoção.")
    
    def list_products(self):
        if not self.__produtos:
            print("=== Nenhum produto no inventário. ===")
            return
        
        print("=== Lista de Produtos ===")
        print("-" * 40)
        for produto in self.__produtos:
            print(produto)
        print("-" * 40)
        print(f"Total: {len(self.__produtos)} produto(s)")
    
    def get_product(self, id_produto=None, nome_produto=None):
        if id_produto:
            for produto in self.__produtos:
                if produto.id == id_produto:
                    return produto
            raise ProductNotFoundError(id_produto=id_produto)
        elif nome_produto:
            for produto in self.__produtos:
                if produto.nome.lower() == nome_produto.lower():
                    return produto
            raise ProductNotFoundError(nome_produto=nome_produto)
        else:
            raise ValueError("É necessário fornecer um ID ou nome do produto para busca.")

# Função para exibir o menu
def exibir_menu():
    print("=== Sistema de Inventário ===")
    print("1. Adicionar produto")
    print("2. Remover produto")
    print("3. Listar todos os produtos")
    print("4. Buscar produto")
    print("5. Sair")
    print("----------------------------")

# Função para limpar a tela
def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

# Função principal
def main():
    inventario = Inventario()
    
    while True:
        limpar_tela()
        exibir_menu()
        
        try:
            opcao = input("Escolha uma opção: ")
            
            if opcao == "1":
                limpar_tela()
                print("=== Adicionar Produto ===")
                print("1. Eletrônico")
                print("2. Comida")
                print("------------------------")
                
                tipo = input("Tipo de produto: ")
                
                nome = input("Nome do produto: ")
                preco = float(input("Preço do produto: R$ "))
                
                if tipo == "1":
                    garantia = int(input("Garantia (meses): "))
                    produto = Eletronico(inventario._Inventario__gerar_id(), nome, preco, garantia)
                elif tipo == "2":
                    validade = input("Data de validade (DD/MM/AAAA): ")
                    produto = Comida(inventario._Inventario__gerar_id(), nome, preco, validade)
                else:
                    print("Tipo inválido!")
                    input("Pressione Enter para continuar...")
                    continue
                
                inventario.add_product(produto)
                input("Pressione Enter para continuar...")
                
            elif opcao == "2":
                limpar_tela()
                print("=== Remover Produto ===")
                print("1. Por ID")
                print("2. Por nome")
                print("----------------------")
                
                opcao_remocao = input("Escolha como remover: ")
                
                if opcao_remocao == "1":
                    try:
                        id_produto = int(input("ID do produto a remover: "))
                        inventario.remove_product(id_produto=id_produto)
                    except ValueError:
                        print("Erro: ID deve ser um número inteiro.")
                elif opcao_remocao == "2":
                    nome = input("Nome do produto a remover: ")
                    inventario.remove_product(nome_produto=nome)
                else:
                    print("Opção inválida!")
                
                input("Pressione Enter para continuar...")
                
            elif opcao == "3":
                limpar_tela()
                inventario.list_products()
                input("Pressione Enter para continuar...")
                
            elif opcao == "4":
                limpar_tela()
                print("=== Buscar Produto ===")
                print("1. Por ID")
                print("2. Por nome")
                print("----------------------")
                
                opcao_busca = input("Escolha como buscar: ")
                
                if opcao_busca == "1":
                    try:
                        id_produto = int(input("ID do produto a buscar: "))
                        produto = inventario.get_product(id_produto=id_produto)
                        print("=" * 40)
                        print(produto)
                        print("=" * 40)
                    except ValueError:
                        print("Erro: ID deve ser um número inteiro.")
                elif opcao_busca == "2":
                    nome = input("Nome do produto a buscar: ")
                    produto = inventario.get_product(nome_produto=nome)
                    print("=" * 40)
                    print(produto)
                    print("=" * 40)
                else:
                    print("Opção inválida!")
                
                input("Pressione Enter para continuar...")
                
            elif opcao == "5":
                limpar_tela()
                print("Obrigado por usar o Sistema de Inventário FastStock!")
                print("Até logo!")
                break
                
            else:
                print("Opção inválida!")
                input("Pressione Enter para continuar...")
                
        except ValueError as e:
            print(f"Erro: Valor inválido inserido! ({e})")
            input("Pressione Enter para continuar...")
        except ProductNotFoundError as e:
            print(e)
            input("Pressione Enter para continuar...")
        except Exception as e:
            print(f"Erro inesperado: {e}")
            input("Pressione Enter para continuar...")

if __name__ == "__main__":
    main()