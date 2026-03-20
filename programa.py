# Autor: Felipe Tenório Públio Silva
# Componente Curricular: Algoritmos I
# Concluido em: 06/06/2025
# Declaro que este código foi elaborado por mim de forma individual e não contém nenhum
# trecho de código de outro colega ou de outro autor, tais como provindos de livros e
# apostilas, e páginas ou documentos eletrônicos da Internet. Qualquer trecho de código
# de outra autoria que não a minha está destacado com uma citação para o autor e a fonte
# do código, e estou ciente que estes trechos não serão considerados para fins de avaliação.
# Sistema operacional usado: Windows 11
#Versão do python: 3.13.3

from biblioteca import *


#Recebendo dados do arquivo dados.csv
arquivo = "dados.csv"
try:
     with open(arquivo) as file:
          data_clientes = file.readlines()
except:
     with open(arquivo, mode='w') as file:
          file.write('Nome;Categoria;Cashback\n')
     with open(arquivo) as file:
          data_clientes = file.readlines()

#Transformando os dados do arquivo em um dicionario com valores em formato de lista
dicionario = dict()
chaves = data_clientes[0].strip('\n').split(';')
for i in range(len(data_clientes)):
     data_clientes[i] = data_clientes[i].strip('\n').split(';')

for c in chaves:
     dicionario[c] = []

for i in range(1, len(data_clientes)):
     for x in range(len(chaves)):
          dicionario[chaves[x]].append(data_clientes[i][x])

#Menu de opções
continuar = 0
while continuar == 0:
     acao = input('\nDigite [0] fazer o pedido de um cliente. \nDigite [1] para mostrar o histórico de pedidos. \nDigite [2] para sair do programa.\n')
     match acao:
          # Case 0: tira o pedido do cliente
          case '0':
               validacao = 0
               while validacao == 0:
                    #Registrar o cliente nos dados ou indentificador o cliente nos dados
                    nome = input('Digite o nome do cliente: \n').lower()
                    if ';' in nome or chr(92) in nome:
                         print('Simbólos não permitidos foram utilizados.')
                         validacao = 0
                    else:
                         validacao = 1
               cliente = Cliente(dicionario, nome)
               if cliente.identificador == None:
                    dicionario[chaves[0]].append(nome)
                    v_categoria = 0
                    while v_categoria == 0:
                         categoria = input('\nDigite o número correspondente a categoria do cliente: \n[1] Estudante \n[2] Profesor ou funcionário \n[3] Outro\n')
                         match categoria:
                              case '1':
                                   dicionario[chaves[1]].append('estudante')
                                   v_categoria = 1
                              case '2':
                                   dicionario[chaves[1]].append('professor ou funcionario')
                                   v_categoria = 1
                              case '3':
                                   dicionario[chaves[1]].append('outro')
                                   v_categoria = 1
                              case _:
                                   print('Opção inválida.')
                                   v_categoria = 0
                    dicionario[chaves[2]].append('0')
                    print('O cliente foi registrado\n')
                    cliente = Cliente(dicionario, nome)
               else:
                    print('Cliente indentificado\n')

          #Tirando o pedido do cliente e atualizando as informações de dados.csv e historico_pedidos.csv
               pedido = Pedido()
               pedido.escolher_base()
               pedido.escolher_adicional()
               pedido.verificar_desconto(cliente.categoria)
               pedido.escolher_cashback(cliente)
               resumo_pedido(pedido, cliente)
               cliente.atualizar_cahback(dicionario)
               registro_pedido(pedido, cliente)
     #Encerrar programa
          case '1':
               try:
                    mostrar_registro()
               except:
                    print('Não foi feito nenhum pedido até o momento.')
          case '2':
               continuar = 1

#Guardar informações no aruivos 'dados.csv'
lista = ['Nome;Categoria;Cashback\n']
for i in range(len(dicionario[chaves[0]])):
     string = dicionario[chaves[0]][i]+';'+dicionario[chaves[1]][i]+';'+dicionario[chaves[2]][i]+'\n'
     lista.append(string)
dados = str()
for i in range(len(lista)):
     dados += lista[i]

with open(arquivo, mode='w') as file:
     file.write(dados)