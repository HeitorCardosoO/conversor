# Nome: Heitor de Oliveira Cardoso
# Turma: 1º AMS

# Função 1: Converte Celsius para Fahrenheit
def celsius_para_fahrenheit(celsius):
    fahrenheit = (celsius * 1.8) + 32
    return fahrenheit

# Função 2: Converte Fahrenheit para Celsius
def fahrenheit_para_celsius(fahrenheit):
    celsius = (fahrenheit - 32) / 1.8
    return celsius

opcao = ""

# Laço de repetição para manter o menu funcionando
while opcao != "2":
    print("1 - Celsius para Fahrenheit")
    print("2 - Fahrenheit para Celsius")
    
    opcao = input("Escolha uma opção: ")
    
    # Verifica qual opção foi escolhida
    if opcao == "1":
        temp = float(input("Digite a temperatura em Celsius: "))
        resultado = celsius_para_fahrenheit(temp)
        print(f"Resultado: {resultado:.2f} °F")
        
    elif opcao == "2":
        temp = float(input("Digite a temperatura em Fahrenheit: "))
        resultado = fahrenheit_para_celsius(temp)
        print(f"Resultado: {resultado:.2f} °C")
        
    else:
        print("Opção inválida! Tente novamente.")
