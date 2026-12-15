"""Executa a matriz local. Cada cenário inicia um processo com dados novos."""
from datetime import datetime
from pathlib import Path
import subprocess
import sys


CENARIOS = {
    "L01": "primeiro_teste.py --empresa A --operador A",
    "L02": "primeiro_teste.py --empresa B --operador B",
    "L03": "primeiro_teste.py --empresa B --operador A",
    "L04": "primeiro_teste.py --retestar-vinculo",
    "D01": "primeiro_teste.py --testar-aparelhos",
    "A01": "teste_aprovacao.py --caso permitida",
    "A02": "teste_aprovacao.py --caso perda-alcada",
    "A03": "teste_aprovacao.py --caso outra-empresa",
    "A04": "teste_aprovacao.py --caso segundo-representante",
    "V01": "teste_verificacao.py --resultado falha",
    "V02": "teste_verificacao.py --resultado sucesso --testar-consumo",
    "V03": "teste_aprovacao_por_pedido.py",
}


def executar():
    selecionados = list(dict.fromkeys(sys.argv[1:])) or list(CENARIOS)
    if any(codigo not in CENARIOS for codigo in selecionados):
        raise SystemExit("IDs validos: " + ", ".join(CENARIOS))
    print("Flask local | dados simulados | " + datetime.now().astimezone().isoformat(timespec="seconds"))
    for codigo in selecionados:
        comando = CENARIOS[codigo]
        print(f"\n[{codigo}] python {comando}", flush=True)
        resultado = subprocess.run(
            [sys.executable, "-E", "-s", "-B", *comando.split()],
            cwd=Path(__file__).resolve().parent,
        )
        if resultado.returncode:
            raise SystemExit(f"Falha em {codigo}. Rodada interrompida.")
    print(f"\n{len(selecionados)}/{len(selecionados)} cenarios passaram.")


if __name__ == "__main__":
    executar()
