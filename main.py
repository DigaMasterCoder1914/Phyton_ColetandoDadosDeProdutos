count = 0

x = int(input("Quantas peças deseja analisar?"))

while(count < x):
  
  
 
 
  print("Insira os seguintes dados do produto:")

  nome = input("Digite seu nome:")
  numero_de_vendas = float(input("Numero de vendas:"))
  regiao=input("Qual Região vendeu mais:")
  preco = float(input("qual seu preço:"))
  custo = float(input("Qual custo por peça:"))
 

  faturamento = numero_de_vendas * preco
  lucro = faturamento - custo * numero_de_vendas 
 
  with open("dados_produto.csv","a") as arquivo:
   arquivo.write(f"{nome} vendeu {numero_de_vendas} a :{preco} reais e faturou {faturamento} com lucro de { lucro}\n")
  count += 1
  



