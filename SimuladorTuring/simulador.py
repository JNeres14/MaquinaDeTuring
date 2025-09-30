import json
import sys


def carregar_maquina_turing(caminho_arquivo_json):
    try:
        with open(caminho_arquivo_json, 'r', encoding='utf-8') as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        print(f"Erro: O ficheiro de especificações '{caminho_arquivo_json}' não foi encontrado.")
        sys.exit(1)  # Termina o programa com um código de erro
    except json.JSONDecodeError:
        print(f"Erro: O ficheiro '{caminho_arquivo_json}' não é um JSON válido.")
        sys.exit(1)


def carregar_fita_entrada(caminho_arquivo_txt):
    try:
        with open(caminho_arquivo_txt, 'r', encoding='utf-8') as arquivo:
            return list(arquivo.readline().strip())
    except FileNotFoundError:
        print(f"Erro: O ficheiro de entrada '{caminho_arquivo_txt}' não foi encontrado.")
        sys.exit(1)


def simular_maquina_turing(especificacoes, fita_inicial):
    estado_atual = especificacoes['initial']
    estados_finais = set(especificacoes['final'])
    transicoes_lista = especificacoes['transitions']
    simbolo_branco = especificacoes.get('white', '_')  # Usa '_' como padrão se não for especificado

    transicoes = {}
    for t in transicoes_lista:
        transicoes[(t['from'], t['read'])] = (t['to'], t['write'], t['dir'])

    fita = list(fita_inicial)
    posicao_cabeca = 0
    passos = 0
    limite_passos = 10000

    while passos < limite_passos:
        # Se a cabeça sair dos limites da fita, lê o símbolo em branco
        simbolo_atual = fita[posicao_cabeca] if 0 <= posicao_cabeca < len(fita) else simbolo_branco

        if (estado_atual, simbolo_atual) not in transicoes:
            # Se não houver transição, a máquina pára
            resultado_final = estado_atual in estados_finais
            return resultado_final, "".join(fita)

        novo_estado, simbolo_escrever, direcao = transicoes[(estado_atual, simbolo_atual)]

        if 0 <= posicao_cabeca < len(fita):
            fita[posicao_cabeca] = simbolo_escrever
        elif direcao == 'R':
            fita.append(simbolo_escrever)
        elif direcao == 'L':
            fita.insert(0, simbolo_escrever)
            posicao_cabeca += 1

        if direcao == 'R':
            posicao_cabeca += 1
        elif direcao == 'L':
            posicao_cabeca -= 1

        estado_atual = novo_estado
        passos += 1

    print(f"Aviso: Limite de {limite_passos} passos atingido. A máquina pode estar em loop infinito.")
    return estado_atual in estados_finais, "".join(fita)

def main():
    arquivo_json = "duplo_bal.json"
    arquivo_entrada = "duplobal3.in"

    arquivo_saida = "fita_final.txt"

    print(f"A executar simulação com '{arquivo_json}' e entrada '{arquivo_entrada}'...")

    especificacoes = carregar_maquina_turing(arquivo_json)
    fita_inicial = carregar_fita_entrada(arquivo_entrada)

    aceite, fita_final = simular_maquina_turing(especificacoes, fita_inicial)

    with open(arquivo_saida, 'w', encoding='utf-8') as f:
        f.write(fita_final)

    if aceite:
        print("aceita")
    else:
        print("rejeita")

    print(f"Fita final guardada em '{arquivo_saida}'.")

if __name__ == "__main__":
    main()
