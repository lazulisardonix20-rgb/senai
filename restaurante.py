print("=== Lá no Charuri ===")
print(" "*4, "Lanchonete" )

nome_cliente = input ("Por favor, digite seu nome: ")
print(f"Olá, {nome_cliente}")

print ("=== NOSSO CARDÁPIO === ")
print ("1. Hambúrguer matador - R$ 39,59")
print ("2. Cachorro quente - R$ 31,39")
print ("3. Batata frita - R$ 26,59")
# Recebendo dados do pedido
print ("\n Faça seu pedido")
qtd_hamburguer = int (input ("Quantos hambúrgueres você deseja?"))
qtd_cac_quente = int (input ("Quantos cachorros quentes você deseja?"))
qtd_batata_frita = int (input ("Quantas batatas fritas você deseja? "))
# Fechando a conta

total_hamburguer = qtd_hamburguer * 39.59
total_cac_quente = qtd_cac_quente * 31.39
total_batata_frita = qtd_batata_frita * 26.59

valor_total = total_hamburguer + total_cac_quente + total_batata_frita

# Exibindo o cupom fiscal
print ("\n" + "="*30)
print (" " * 8  + "CUPOM FISCAL" + " " * 8)
print ("=" * 30)

print (f"Cliente: {nome_cliente}")

print (f"Hamburguer matador: {total_hamburguer}")
print (f"Cachorro quente: {total_cac_quente}")
print (f"Batata frita: {total_batata_frita}")

print (f"Total do pedido: {valor_total}")


