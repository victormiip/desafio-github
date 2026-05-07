def main():
    operacao = input("Digite a operação (+, -, *, /): ").strip()
    num1 = int(input("Digite o primeiro número: ").strip())
    num2 = int(input("Digite o segundo número: ").strip())

    if operacao == "+":
        resultado = num1 + num2
    elif operacao == "-":
        resultado = num1 - num2
    elif operacao == "*":
        resultado = num1 * num2
    elif operacao == "/":
        if num2 == 0:
            print("ANIMAL, não existe divisão por zero.")
            return
        resultado = num1 / num2
    else:
        print("Operação inválida")
        return

    print("Resultado:", resultado)


if __name__ == '__main__':
    main()
