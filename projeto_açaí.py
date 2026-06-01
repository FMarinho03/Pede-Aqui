from time import sleep
nutella=0
pacoca=0
mm=0
red='\033[31m'
end='\033[m'
opcao=''
valor=0
adicionais=0
quantidade = 1
quantidadeInput =''
desconto=0


while opcao != '4':
    adicionais=0
    print(f'\n{'='*28}')
    print(f'          PEDEAQUI')
    print('='*28)
    print(f'''MENU:
[ 1 ] Açaí 300ml (R$ 10,00)
[ 2 ] Açaí 400ml (R$ 12,00)
[ 3 ] Açaí 500ml (R$ 14,00)
[ 4 ] Sair''')
    opcao=input(f'Digite sua opção: ')
    if opcao == '1':
        while True:
            quantidadeInput = input(f"Quantidade: ").strip() 

            if quantidadeInput.isnumeric():
                quantidade = int(quantidadeInput)
                if quantidade > 0:
                    break 
                else:
                    print(f"{red}Você deve colocar uma quantidade.{end}")
            else:
                print(f"{red}Entrada inválida! Digite apenas números inteiros.{end}")

        while adicionais != '4':
            valor+=10
            print(f'''\n{'='*28}\n          PEDEAQUI\n{'='*28}
ADICIONAIS:
[ 1 ] Nutella (R$ 2,00)
[ 2 ] Paçoca (R$ 1,50)
[ 3 ] M&M (R$ 1,00)
[ 4 ] Cancelar pedido
[ 5 ] Concluir pedido                 
Quantidade: [{nutella}]Nutella, [{pacoca}]Paçoca, [{mm}]M&M''')
            adicionais=input('Digite sua opção: ')
            if adicionais=='1':
                nutella+=1
                valor+=(-10)+2
            if adicionais=='2':
                pacoca+=1
                valor+=(-10)+1.5
            if adicionais=='3':
                mm+=1
                valor+=(-10)+1
            if adicionais=='4':
                print('\nCANCELANDO...')
                sleep(2)
                opcao='1'
                valor=0
                nutella = 0
                mm = 0
                pacoca = 0
            if adicionais=='5':
                valortotal=(float((nutella*2+pacoca*1.5+mm)*quantidade+quantidade*10))
                print('\nGERANDO RELATÓRIO DO PEDIDO...')
                sleep(2)
                print(f'''\n{"="*22}
 RELATÓRIO DO PEDIDO:
{'='*22}
[{quantidade}]Açaí 300ml R${float(quantidade*10):.2f}
Adicionais:
[{nutella}]Nutella R${float(nutella*2):.2f}
[{pacoca}]Paçoca R${float(pacoca*1.5):.2f}
[{mm}]M&M R${float(mm):.2f}''')
                if quantidade>=3:
                    desconto=valortotal
                    valortotal*=0.9
                    desconto*=0.1
                print(f'Desconto: R${desconto:.2f}\nValor total: R${valortotal:.2f}')
                opcao='1'
                adicionais='4'
                sleep(10)
                nutella=0
                pacoca=0
                mm=0

    if opcao == '2':
        while True:
            quantidadeInput = input(f"Quantidade: ").strip() 

            if quantidadeInput.isnumeric():
                quantidade = int(quantidadeInput)
                if quantidade > 0:
                    break 
                else:
                    print(f"{red}Você deve colocar uma quantidade.{end}")
            else:
                print(f"{red}Entrada inválida! Digite apenas números inteiros.{end}")

        while adicionais != '4':
            valor+=12
            print(f'''\n{'='*28}\n          PEDEAQUI\n{'='*28}
ADICIONAIS:
[ 1 ] Nutella (R$ 2,00)
[ 2 ] Paçoca (R$ 1,50)
[ 3 ] M&M (R$ 1,00)
[ 4 ] Cancelar pedido
[ 5 ] Concluir pedido                 
Quantidade: [{nutella}]Nutella, [{pacoca}]Paçoca, [{mm}]M&M''')
            adicionais=input('Digite sua opção: ')
            if adicionais=='1':
                nutella+=1
                valor+=(-12)+2
            if adicionais=='2':
                pacoca+=1
                valor+=(-12)+1.5
            if adicionais=='3':
                mm+=1
                valor+=(-12)+1
            if adicionais=='4':
                print('\nCANCELANDO...')
                sleep(2)
                valor=0
                nutella = 0
                mm = 0
                pacoca = 0
            if adicionais=='5':
                valortotal=(float((nutella*2+pacoca*1.5+mm)*quantidade+quantidade*12))
                print('\nGERANDO RELATÓRIO DO PEDIDO...')
                sleep(2)
                print(f'''\n{"="*22}
 RELATÓRIO DO PEDIDO:
{'='*22}
[{quantidade}]Açaí 400ml R${float(quantidade*12):.2f}
Adicionais:
[{nutella}]Nutella R${float(nutella*2):.2f}
[{pacoca}]Paçoca R${float(pacoca*1.5):.2f}
[{mm}]M&M R${float(mm):.2f}''')
                if quantidade>=3:
                    desconto=valortotal
                    valortotal*=0.9
                    desconto*=0.1
                print(f'Desconto: R${desconto:.2f}\nValor total: R${valortotal:.2f}')
                opcao='1'
                adicionais='4'
                sleep(10)
                nutella=0
                pacoca=0
                mm=0

            
    if opcao == '3':
        while True:
            quantidadeInput = input(f"Quantidade: ").strip() 

            if quantidadeInput.isnumeric():
                quantidade = int(quantidadeInput)
                if quantidade > 0:
                    break 
                else:
                    print(f"{red}Você dever colocar uma quantidade.{end}")
            else:
                print(f"{red}Entrada inválida! Digite apenas números inteiros.{end}")

        while adicionais != '4':
            valor+=14
            print(f'''\n{'='*28}\n          PEDEAQUI\n{'='*28}
ADICIONAIS:
[ 1 ] Nutella (R$ 2,00)
[ 2 ] Paçoca (R$ 1,50)
[ 3 ] M&M (R$ 1,00)
[ 4 ] Cancelar pedido
[ 5 ] Concluir pedido                 
Quantidade: [{nutella}]Nutella, [{pacoca}]Paçoca, [{mm}]M&M''')
            adicionais=input('Digite sua opção: ')
            if adicionais=='1':
                nutella+=1
                valor+=(-14)+2
            if adicionais=='2':
                pacoca+=1
                valor+=(-14)+1.5
            if adicionais=='3':
                mm+=1
                valor+=(-14)+1
            if adicionais=='4':
                print('\nCANCELANDO...')
                sleep(2)
                valor=0
                nutella = 0
                mm = 0
                pacoca = 0
            if adicionais=='5':
                valortotal=(float((nutella*2+pacoca*1.5+mm)*quantidade+quantidade*14))
                print('\nGERANDO RELATÓRIO DO PEDIDO...')
                sleep(2)
                print(f'''\n{"="*22}
 RELATÓRIO DO PEDIDO:
{'='*22}
[{quantidade}]Açaí 500ml R${float(quantidade*14):.2f}
Adicionais:
[{nutella}]Nutella R${float(nutella*2):.2f}
[{pacoca}]Paçoca R${float(pacoca*1.5):.2f}
[{mm}]M&M R${float(mm):.2f}''')
                if quantidade>=2:
                    desconto=valortotal
                    valortotal*=0.9
                    desconto*=0.1
                print(f'Desconto: {desconto:.2f}\nValor total: R${valortotal:.2f}')
                opcao='1'
                adicionais='4'
                sleep(10)
                nutella=0
                pacoca=0
                mm=0
    if opcao == '4':
        print(f'\nENCERRANDO...')
        sleep(2)
    else:
        if opcao=='1':
            ''
        else:
            print(f'\n{red}Digite uma opção válida{end}\n')
            sleep(2)     