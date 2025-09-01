import json

pedido_json = '{"id": 1, "cliente": "João", "itens": ["camisa", "calça"]}'

pedido = json.loads(pedido_json)

print("Cliente:", pedido["cliente"])
print("Itens:", pedido["itens"])
