# Fazer uma função que gere todos os bits. (Feito <3)
# Incrementar o dígito menos significativo, se der 1, continue para a próxima
# entrada. Caso der 2, setaremos esse bit em zero e armazenaremos um carry = 1
# para o próximo bit.
# Outra função com as portas lógicas adequadas.
# Ela vai receber expr como argumento, que será onde o usuário vai por
# o circuito ou expressão traduzida para python.
# Se a expressão estiver incorreta, vai ser retornado None

def inputTable(qBits: int) -> list[list[int]]:
    bits: list[int] = [_*0 for _ in range(qBits)]
    inputs: list[list[int]] = [bits.copy()]
    while sum(bits) != qBits:
        index: int = -1
        bits[index] += 1
        carry: int = bits[index]//2
        while carry:
            bits[index] = 0
            index -= 1
            bits[index] += carry
            carry = bits[index]//2
            if sum(bits) == qBits:
                break
        inputs.append(bits.copy())
    return inputs

def getOutput(table: list[list[int]], expr: str) -> list[int]:
    outputs: list[int] = []
    for j in table:
        try:
            outputs.append(int(eval(expr, {"__builtins__": None}, {"j":j})))
        except:
            outputs.append(None)
    return outputs

q1: int = int(input("Digite o número de bits: "))
inTable: list[list[int]] = inputTable(q1)
q2: str = input("Digite a expressão em formato de código, use j. (Ex: A + B => j[0] or j[1]): ")
output: list[int] = getOutput(inTable, q2)

for i in range(len(inTable)):
    print(f"{inTable[i]} -> {output[i]}")
