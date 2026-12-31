"""Executa os 12 testes locais. Cada teste inicia um processo com dados novos."""
from datetime import datetime
from pathlib import Path
import subprocess
import sys


# Nome curto, para escolher um teste: nome que aparece na saida e comando executado.
CENARIOS = {
    # 1. Quem pode aprovar o pedido?
    "aprovacao": ("Representante com alcada aprova o pedido", "teste_aprovacao.py --caso permitida"),
    "alcada-retirada": ("Representante perde a alcada antes de confirmar", "teste_aprovacao.py --caso perda-alcada"),
    "outra-empresa": ("Representante de outra empresa tenta aprovar", "teste_aprovacao.py --caso outra-empresa"),
    "outro-representante": ("Outro representante assume o pedido", "teste_aprovacao.py --caso segundo-representante"),
    # 2. Qual celular pode abrir o relatorio?
    "troca-de-celular": ("Operador A troca de celular", "primeiro_teste.py --testar-aparelhos"),
    # 3. A pessoa ainda pode ler os dados dessa empresa?
    "operador-a": ("Operador A abre o relatorio da Empresa A", "primeiro_teste.py --empresa A --operador A"),
    "operador-b": ("Operador B abre o relatorio da Empresa B", "primeiro_teste.py --empresa B --operador B"),
    "relatorio-de-outra-empresa": ("Operador A pede o relatorio da Empresa B", "primeiro_teste.py --empresa B --operador A"),
    "vinculo-retirado": ("Operador A perde o vinculo sem sair da conta", "primeiro_teste.py --retestar-vinculo"),
    # 4. Quando o pedido pode ser encerrado?
    "verificacao-falha": ("A verificacao de identidade falha", "teste_verificacao.py --resultado falha"),
    "pedido-repetido": ("O mesmo pedido e usado de novo", "teste_verificacao.py --resultado sucesso --testar-consumo"),
    "segundo-pedido": ("Um segundo pedido tenta usar a aprovacao do primeiro", "teste_aprovacao_por_pedido.py"),
}


def executar():
    selecionados = list(dict.fromkeys(sys.argv[1:])) or list(CENARIOS)
    if any(curto not in CENARIOS for curto in selecionados):
        raise SystemExit("Nomes validos: " + ", ".join(CENARIOS))
    print("Flask local | dados simulados | " + datetime.now().astimezone().isoformat(timespec="seconds"))
    for curto in selecionados:
        nome, comando = CENARIOS[curto]
        print(f"\n[{nome}] python {comando}", flush=True)
        resultado = subprocess.run(
            [sys.executable, "-E", "-s", "-B", *comando.split()],
            cwd=Path(__file__).resolve().parent,
        )
        if resultado.returncode:
            raise SystemExit(f"Falha em: {nome}. Rodada interrompida.")
    print(f"\n{len(selecionados)}/{len(selecionados)} cenarios passaram.")


if __name__ == "__main__":
    executar()
