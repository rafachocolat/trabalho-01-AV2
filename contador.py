def calcular_media(lista_notas):
    if not lista_notas:
        return 0
    return sum(lista_notas) / len(lista_notas)

def encontrar_maior_nota(lista_notas):
    if not lista_notas:
        return None
    return max(lista_notas)

def encontrar_menor_nota(lista_notas):
    if not lista_notas:
        return None
    return min(lista_notas)


def coletar_notas():
    notas_aluno = []
    print("=== Controle de Notas ===")
    while True:
        entrada = input("Digite uma nota (ou \'sair\' para encerrar): ")
        if entrada.lower() == "sair":
            break
        try:
            nota = float(entrada)
            if 0 <= nota <= 10:
                notas_aluno.append(nota)
            else:
                print("Digite uma nota entre 0 e 10.")
        except ValueError:
            print("Entrada inválida. Digite um número ou \'sair\'.")
    return notas_aluno

def exibir_resultados(notas_aluno):
    if notas_aluno:
        print("\n--- Resultados ---")
        print(f"Média: {calcular_media(notas_aluno):.2f}")
        print(f"Maior: {encontrar_maior_nota(notas_aluno)}")
        print(f"Menor: {encontrar_menor_nota(notas_aluno)}")
    else:
        print("Nenhuma nota foi informada.")

def main():
    lista_de_notas = coletar_notas()
    exibir_resultados(lista_de_notas)

if __name__ == "__main__":
    main()