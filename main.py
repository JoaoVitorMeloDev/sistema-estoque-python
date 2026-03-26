from models.produto import Produto
from services.estoque import Estoque

estoque = Estoque()

p1 = Produto("Telescópio", 10)
p2 = Produto("Teclado", 5)
p3 = Produto("Mouse", 15)
p4 = Produto("Monitor", 7)
p5 = Produto("Impressora", 3)
p6 = Produto("Cadeira Gamer", 12)
p7 = Produto("Mesa Gamer", 8)

estoque.adicionar_produto(p1)
estoque.adicionar_produto(p2)
estoque.adicionar_produto(p3)
estoque.adicionar_produto(p4)
estoque.adicionar_produto(p5)
estoque.adicionar_produto(p6)
estoque.adicionar_produto(p7)


estoque.listar_produtos()

produto = estoque.buscar_produto("Monitor")

if produto:
    print("\nProduto encontrado:")
    produto.mostrar_dados()

estoque.atualizar_quantidade("Monitor", 20)

estoque.listar_produtos()