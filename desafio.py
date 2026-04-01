#DESAFIO_3: Gerar loops nos erros do programa de bonus salarial

nome_validado = False
salario_validado = False
bonus_validado = False

#NOME DO USUÁRIO:
while not nome_validado:
    nome = input("Digite seu nome: ")
    if nome.isdigit():
        print("Não insira números!")
    elif len(nome) == 0:
        print("Digite seu nome novamente!")
    elif nome.isspace():
        print("Digite seu nome novamente!")
    else:
        nome_validado = True 

#SALARIO DO USUARIO:
while not salario_validado:
    try :
        salario = float(input("Digite seu salario: "))

        if salario < 0:
            print("Insira um numero positivo")
        else:
            salario_validado = True
        
    
    except ValueError:
        print("Entrada inválida para o salário. Por favor, digite um número.")
        continue

#BONUS DO USUARIO
while not bonus_validado:
    try:
        porcentagem_do_bonus = float(input("porcentagem do bonus em %: ").replace(",","."))
        if  porcentagem_do_bonus < 0:
            print("Bônus não pode ser negativo")
        else:
            bonus_validado = True

    except ValueError:
        print("Apenas números, por favor!")
        continue 

#CÁLCULO DO VALOR DO BONUS 
valor_do_bonus = 1000 + (salario) * (porcentagem_do_bonus) / 100 

print(f"O usuario {nome} possui bonus de {valor_do_bonus}")

salario_total = float(salario) + valor_do_bonus

print(f"O salario total do usuario {nome} é de {salario_total}")