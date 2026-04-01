from datetime import datetime

transacoes = [
    {"id": 1, "valor": -150.00, "categoria": "Alimentação", "data": "2026-03-31"},
    {"id": 2, "valor": 3000.00, "categoria": "Salário", "data": "2026-03-31"},
    {"id": 3, "valor": -2500.00, "categoria": "Investimento", "data": "2026-03-31"},
    {"id": 4, "valor": -10.00, "categoria": "Taxa Bancária", "data": "2026-03-31"},
]

def analisar_transacoes(lista_transacoes: list):
    """Função para processar e resumir transações."""
    saldo_final = 0
    saidas_altas = []

    print(f"--- Relatório Gerado em {datetime.now().strftime('%d/%m/%Y %H:%M')} ---")

    for t in lista_transacoes:
        valor = t["valor"]
        saldo_final += valor

        # Automação de alerta: se a saída for maior que 1000 reais
        if valor < -1000:
            saidas_altas.append(t)

    print(f"Saldo Final do Dia: R$ {saldo_final:.2f}")
    
    if saidas_altas:
        print(f"⚠️ ALERTA: {len(saidas_altas)} transações de alto valor detectadas!")
        for alerta in saidas_altas:
            print(f"  - ID {alerta['id']}: R$ {alerta['valor']} ({alerta['categoria']})")

if __name__ == "__main__":
    analisar_transacoes(transacoes)