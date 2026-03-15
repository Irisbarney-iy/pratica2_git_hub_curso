# terceiro problema: operações matemáticas simples

num1 = float(input("Digite um número: "))
num2 = float(input("Digite outro número: "))

operador = input("Digite a operação (+, -, *, /): ")

if operador == "+":
    resultado = num1 + num2
elif operador == "-":
    resultado = num1 - num2
elif operador == "*":
    resultado = num1 * num2
elif operador == "/":
    if num2 != 0:
        resultado = num1 / num2
    else:
        resultado = "Erro: divisão por zero"
else:
    resultado = "Operação inválida"
print("O resultado da operação é: " + str(resultado))