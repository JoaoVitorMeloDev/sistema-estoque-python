class Estoque:
    def __init__(self):
        self.produtos = []

    def adicionar_produto(self, produto):
        self.produtos.append(produto)
        print(f"Produto '{produto.nome}' adicionado ao estoque.")

    def listar_produtos(self):
        if not self.produtos:
            print("Estoque vazio.")
        else:
            print("\nLista de produtos:")
            for p in self.produtos:
                p.mostrar_dados()

    def buscar_produto(self, nome):
        for produto in self.produtos:
            if produto.nome.lower() == nome.lower():
                return produto
        return None

    def atualizar_quantidade(self, nome, nova_quantidade):
        produto = self.buscar_produto(nome)

        if produto:
            produto.quantidade = nova_quantidade
            print(f"Quantidade de '{nome}' atualizada para {nova_quantidade}.")
        else:
            print(f"Produto '{nome}' não encontrado.")