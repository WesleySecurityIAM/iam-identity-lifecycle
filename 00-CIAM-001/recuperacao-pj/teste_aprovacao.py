"""Exercicio local da REC-001 com identidades e aparelhos ficticios."""
from argparse import ArgumentParser
from datetime import datetime, timedelta, timezone

from flask import abort, g, jsonify, request, session

from primeiro_teste import APARELHOS, app


VINCULOS_REPRESENTANTES = {("representante-a", "empresa-a"), ("representante-b", "empresa-b"), ("representante-a2", "empresa-a")}
ALCADAS = {
    ("representante-a", "empresa-a", "recuperar-acesso"),
    ("representante-b", "empresa-b", "recuperar-acesso"),
    ("representante-a2", "empresa-a", "recuperar-acesso"),
}
PEDIDOS = {}


@app.route("/recuperacoes/<pedido_id>/aprovacao", methods=["GET", "POST"])
def aprovar_recuperacao(pedido_id):
    representante = session.get("representante_id")
    if representante is None:
        abort(401)
    pedido = PEDIDOS.get(pedido_id)
    if pedido is None:
        abort(404)
    empresa = pedido["empresa"]
    if ((representante, empresa) not in VINCULOS_REPRESENTANTES
            or (representante, empresa, pedido["operacao"]) not in ALCADAS):
        g.motivo = ("sem_vinculo_na_empresa" if (representante, empresa) not in VINCULOS_REPRESENTANTES
                    else "sem_alcada_vigente")
        return jsonify(resultado="Aprovacao negada"), 403
    if pedido["estado"] != "pendente" or datetime.now(timezone.utc) >= pedido["expira_em"]:
        return jsonify(resultado="Pedido indisponivel"), 409

    if request.method == "GET":
        return jsonify(
            pedido=pedido_id,
            operador=pedido["operador"],
            empresa=empresa,
            aparelho=pedido["aparelho"],
            operacao=pedido["operacao"],
            efeito="Permite continuar a verificacao de identidade.",
        )

    pedido.update(
        estado="aprovado_aguardando_verificacao",
        aprovado_por=representante,
        aprovado_em=datetime.now(timezone.utc),
    )
    return jsonify(pedido=pedido_id, estado=pedido["estado"])


def conferir(condicao, mensagem):
    if not condicao:
        raise SystemExit(f"Falhou. {mensagem}")


def testar_aprovacao(caso):
    pedido_id = "REC-001"
    pedido = {
        "operador": "operador-a",
        "empresa": "empresa-a",
        "aparelho": "a-novo",
        "operacao": "recuperar-acesso",
        "estado": "pendente",
        "expira_em": datetime.now(timezone.utc) + timedelta(minutes=10),
    }
    PEDIDOS[pedido_id] = pedido
    aparelhos_antes = APARELHOS.copy()
    representante = "representante-b" if caso == "outra-empresa" else "representante-a"
    alcada = (representante, "empresa-a", "recuperar-acesso")
    caminho = f"/recuperacoes/{pedido_id}/aprovacao"

    with app.test_client() as cliente:
        # A sessao ficticia e preparada uma vez pelo cliente de testes.
        with cliente.session_transaction() as sessao:
            sessao["representante_id"] = representante

        tela = cliente.get(caminho)
        print(f"Abertura de {pedido_id}: {tela.status}")
        if caso == "outra-empresa":
            conferir(tela.status_code == 403 and tela.get_json() == {"resultado": "Aprovacao negada"},
                     "A abertura deveria negar acesso sem mostrar dados do pedido.")
        else:
            conferir(tela.status_code == 200, "A tela de aprovacao deveria abrir.")
            contexto = tela.get_json()
            print(f'{contexto["operador"]} | {contexto["empresa"]} | {contexto["aparelho"]}')
            print(contexto["efeito"])

        if caso in ("perda-alcada", "segundo-representante"):
            ALCADAS.remove(alcada)
        try:
            resposta = cliente.post(caminho)
            esperado = 200 if caso == "permitida" else 403
            conferir(resposta.status_code == esperado, f"Era esperado HTTP {esperado}.")
            conferir(APARELHOS == aparelhos_antes, "A confirmacao alterou um aparelho.")
            if caso == "permitida":
                conferir(pedido["estado"] == "aprovado_aguardando_verificacao", "Estado incorreto.")
                conferir(pedido["aprovado_por"] == representante, "Aprovador incorreto.")
            else:
                motivo = "sem_vinculo_na_empresa" if caso == "outra-empresa" else "sem_alcada_vigente"
                conferir(g.get("motivo") == motivo, "Motivo da negativa incorreto.")
                print(f"Decisao interna: {g.motivo}")
                conferir(pedido["estado"] == "pendente" and "aprovado_por" not in pedido,
                         "A negativa modificou a aprovacao.")
                conferir(resposta.get_json() == {"resultado": "Aprovacao negada"},
                         "A negativa retornou dados alem da mensagem generica.")

            print(f"Confirmacao: {resposta.status}")
            print(f'Estado do pedido: {pedido["estado"]}')
            print(f'Celular novo: {APARELHOS[("operador-a", "empresa-a", "a-novo")]}')
            print(f'Celular antigo: {APARELHOS[("operador-a", "empresa-a", "a-antigo")]}')
            print("PASSOU - estados dos aparelhos preservados.")

            if caso == "segundo-representante":
                segundo = app.test_client()
                with segundo.session_transaction() as sessao:
                    sessao["representante_id"] = "representante-a2"
                segunda_abertura = segundo.get(caminho)
                conferir(segunda_abertura.status_code == 200, "O segundo representante deveria abrir o pedido.")
                segunda_confirmacao = segundo.post(caminho)
                print(f"Abertura pelo segundo representante: {segunda_abertura.status}")
                print(f"Confirmacao pelo segundo representante: {segunda_confirmacao.status}")
                conferir(segunda_confirmacao.status_code == 200
                         and pedido["estado"] == "aprovado_aguardando_verificacao"
                         and pedido.get("aprovado_por") == "representante-a2",
                         "O segundo representante deveria aprovar a mesma REC-001.")
                conferir(APARELHOS == aparelhos_antes, "A segunda confirmacao alterou um aparelho.")
                print(f'Estado final do pedido: {pedido["estado"]}')
                print(f'Aprovado por: {pedido["aprovado_por"]}')
                print("PASSOU - mesma solicitacao e aparelhos preservados.")
        finally:
            if caso in ("perda-alcada", "segundo-representante"):
                ALCADAS.add(alcada)
            PEDIDOS.pop(pedido_id, None)


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--caso", choices=("permitida", "perda-alcada", "outra-empresa", "segundo-representante"), default="permitida")
    testar_aprovacao(parser.parse_args().caso)
