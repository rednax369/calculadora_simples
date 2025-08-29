def calculadora (num1, num2, operacao): # Define a função "calculadora" que recebe 3 parâmetros: dois números e a operação
    """
    Calculadora simples que aceita quatro operações básicas
    """  #Docstring: descrição da função, explicando que ela faz uma calculadora básica

    if operacao == "+":                   #Se a operação for soma
        return num1 + num2                # Retorna a soma dos dois números
    elif operacao == "-":                 # Se a operação for subtração
        return num1 - num2               # Retorna a subtração
    elif operacao == "*":                 # Se a operação for multiplicação
        return num1 * num2                # Retorna a multiplicação
    elif operacao == "/":                 # Se a operação for divisão
        if num2 == 0:
            return "Erro: Divisão por zero!" # Se for, retorna mensagem de erro
        return num1 / num2                 # Caso contrário, retorna a divisão
    else:                                  # Se a operação não for nenhuma das quatro anteriores
        return "Erro: Operação inválida!"  # Retorna mensagem de erro
    
 # Parte interativa
print('=== Calculadora Sinmples ===')   #Exibe o  título da calculadora no console
n1 = float(input('Digite o primeiro número:  ')) # Pede ao usuário o primeiro número
n2 = float(input('Digite o segundo número: ')) # Pede ao usuário o segundo número
op = input('Digite a operação (+, -, *, /): ') #Pede ao usuário qual operação deseja realizar

resultado = calculadora(n1, n2, op) # Chama a função calculadora passando os valores digitados
print('Resultado:', resultado)      # Mostra no console o resultado retornado pela função