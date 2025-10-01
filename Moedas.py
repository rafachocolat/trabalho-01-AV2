def real_para_dolar(valor, cotacao):
    return valor / cotacao

def dolar_para_real(valor, cotacao):
    return valor * cotacao

def converter_moeda(valor, cotacao, tipo="real_para_dolar"):
    if tipo == "real_para_dolar":
        return real_para_dolar(valor, cotacao)
    elif tipo == "dolar_para_real":
        return dolar_para_real(valor, cotacao)
    else:
        raise ValueError("Tipo de conversão inválido. Use \'real_para_dolar\' ou \'dolar_para_real\'.")


valor = float(input("Digite o valor: "))
cotacao = float(input("Digite a cotação do dólar: "))
tipo_conversao = input("Digite o tipo de conversão (real_para_dolar ou dolar_para_real, padrão é real_para_dolar): ")

if tipo_conversao.lower() == "dolar_para_real":
    resultado = converter_moeda(valor, cotacao, tipo="dolar_para_real")
    print(f"\n{valor:.2f} dólares equivalem a {resultado:.2f} reais.")
else:
    resultado = converter_moeda(valor, cotacao, tipo="real_para_dolar")
    print(f"\n{valor:.2f} reais equivalem a {resultado:.2f} dólares.")    