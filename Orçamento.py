
import csv
from datetime import datetime

# Valores base
BASE = {
    "apartamento": 700.0,
    "casa": 900.0,
    "estudio": 1200.0
}
VALOR_CONTRATO = 2000.0  
MAXIMO_CONTRATO = 5

def calcula_aluguel(tipo, quartos, vaga=False, est_vagas_extra=0, sem_criancas=False):
    valor = BASE[tipo]
    if tipo == "apartamento":
        if quartos == 2:
            valor += 200.0
        if vaga:
            valor += 300.0
        if sem_criancas:
            valor *= 0.95  # desconto 5%
    elif tipo == "casa":
        if quartos == 2:
            valor += 250.0
        if vaga:
            valor += 300.0
    elif tipo == "estudio":
        # estúdio valor base já incluso
        if vaga:
            # estúdio: 2 vagas por 250, mais vagas extras a 60 cada
            valor += 250.0
            if est_vagas_extra > 2:
                extra = est_vagas_extra - 2
                valor += 60.0 * extra
    return round(valor, 2)

def main():
    print("=== Gerador de Orçamento — R.M Imobiliária ===")
    tipo = ""
    while tipo not in ("apartamento","casa","estudio"):
        tipo = input("Tipo (apartamento / casa / estudio): ").strip().lower()

    quartos = 1
    if tipo in ("apartamento","casa"):
        q = input("Número de quartos (1 ou 2): ").strip()
        quartos = 2 if q == "2" else 1

    vaga = False
    est_vagas_extra = 0
    if tipo in ("apartamento","casa"):
        r = input("Deseja vaga de garagem? (s/n): ").strip().lower()
        vaga = (r == "s")
    elif tipo == "estudio":
        r = input("Deseja vagas de estacionamento? (s/n): ").strip().lower()
        if r == "s":
            try:
                n = int(input("Quantas vagas no total (ex: 2, 3, ...): ").strip())
                est_vagas_extra = n
                vaga = n > 0
            except:
                est_vagas_extra = 0
                vaga = False

    sem_criancas = False
    if tipo == "apartamento":
        r = input("Possui crianças? (s/n): ").strip().lower()
        sem_criancas = (r == "n")

    # Parcelas do contrato
    parcelas = 1
    try:
        p = int(input(f"Parcelar contrato? (1 a {MAXIMO_CONTRATO}): ").strip())
        if 1 <= p <= MAXIMO_CONTRATO:
            parcelas = p
    except:
        parcelas = 1

    aluguel_mensal = calcula_aluguel(tipo, quartos, vaga, est_vagas_extra, sem_criancas)
    parcela_contrato = round(VALOR_CONTRATO / parcelas, 2)

    print("\nResumo do Orçamento:")
    print(f"Tipo: {tipo.title()}")
    print(f"Quartos: {quartos}")
    print(f"Vaga(s): {'Sim' if vaga else 'Não'} {'(' + str(est_vagas_extra) + ' vagas)' if tipo=='estudio' and est_vagas_extra>0 else ''}")
    print(f"Aluguel mensal: R$ {aluguel_mensal:.2f}")
    print(f"Contrato total: R$ {VALOR_CONTRATO:.2f} em {parcelas}x -> parcela: R$ {parcela_contrato:.2f}")
    print("\nGerando arquivo CSV com 12 parcelas...")

    # Gera CSV com 12 meses
    now = datetime.now()
    filename = f"orcamento_{tipo}_{now.strftime('%Y%m%d_%H%M%S')}.csv"
    with open(filename, mode='w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(["Mes", "Aluguel", "Parcela_Contrato", "Total"])
        for mes in range(1, 13):
            parcela = parcela_contrato if mes <= parcelas else 0.0
            total = round(aluguel_mensal + parcela, 2)
            writer.writerow([mes, f"{aluguel_mensal:.2f}", f"{parcela:.2f}", f"{total:.2f}"])

    print(f"Arquivo gerado: {filename}")
    print("Conteúdo exemplo (primeiras 3 linhas):")
    # print exemplo
    with open(filename, 'r', encoding='utf-8') as f:
        for i, line in enumerate(f):
            print(line.strip())
            if i >= 2:
                break

if __name__ == "__main__":
    main()
