# Fazer uma função que gere todos os bits. (Feito <3)
# Incrementar o dígito menos significativo, se der 1, continue para a próxima
# entrada. Caso der 2, setaremos esse bit em zero e armazenaremos um carry = 1
# para o próximo bit.
# Outra função com as portas lógicas adequadas.
# Como eu não sei como customizar com argumentos, eles serão escritos diretamente
# nessa função.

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

def getOutput(table: list[list[int]]) -> list[int]:
    outputs: list[int] = []
    for j in table:
        # Coloque a lógica das portas aqui.
        # Vou colocar um exemplo, por hora.
        # j[0] = p, j[1] = i, j[2] = f.
        if (j[0] and j[1]) or (not(j[1]) and j[2]):
            outputs.append(1)
        else:
            outputs.append(0)
    return outputs

inTable: list[list[int]] = inputTable(3)
output: list[int] = getOutput(inTable)

for i in range(len(inTable)):
    print(f"{inTable[i]} -> {output[i]}")