

compras = [
    {"produto": "Arroz", "preco": 5.50, "quantidade": 2},
    {"produto": "Feijao", "preco": 7.80, "quantidade": 1},
    {"produto": "Macarrao", "preco": 4.20,"quantidade": 3},
    {"produto": "Oleo", "preco": 6.00, "quantidade": 1},
    {"produto": "Acucar", "preco": 2.50, "quantidade": 5}
]

print("Lista de Compras:")
for item in compras:
    print(f"Produto: {item['produto']} | Quantidade: {item['quantidade']} | Preço Unitário: R${item['preco']:.2f}")

total = sum(item['quantidade'] * item['preco'] for item in compras)

produto_mais_caro = max(compras, key=lambda x: x['preco'])
produto_maior_quantidade = max(compras, key=lambda x: x['quantidade'])

print(f"\nTotal da Compra: R${total:.2f}")
print(f"Total de Itens diferentes: {len(compras)}")
print(f"Total gasto: R${total:.2f}")
print(f"Produto mais caro: {produto_mais_caro['produto']} - R${produto_mais_caro['preco']:.2f}")
print(f"Produto com maior quantidade: {produto_maior_quantidade['produto']} - Quantidade: {produto_maior_quantidade['quantidade']}")
