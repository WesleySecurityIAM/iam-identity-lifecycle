"""Retomada da REC-001 com verificacao simulada no servidor do laboratorio."""
from argparse import ArgumentParser
from datetime import datetime, timedelta, timezone

from flask import abort, jsonify, request, session

from primeiro_teste import APARELHOS, app, preparar_sessao
from teste_aprovacao import PEDIDOS, conferir


VERIFICACOES_SIMULADAS = set()


@app.post("/recuperacoes/<pedido_id>/verificacao")
def confirmar_verificacao(pedido_id):
    operador = session.get("operador_id")
    if not operador:
        abort(401)

    pedido = PEDIDOS.get(pedido_id)
    if pedido is None:
        abort(404)
    aparelho = session.get("aparelho_id")
    if (operador, aparelho) != (pedido["operador"], pedido["aparelho"]):
        return jsonify(resultado="Verificacao negada"), 403

    if (pedido["estado"] != "aprovado_aguardando_verificacao"
            or datetime.now(timezone.utc) >= pedido["expira_em"]):
        return jsonify(resultado="Pedido indisponivel"), 409
    # A verificacao foi simulada no servidor. O pedido HTTP nao fornece esse resultado.
    if (pedido_id, operador, aparelho) not in VERIFICACOES_SIMULADAS:
        return jsonify(resultado="Verificacao nao concluida"), 403

    novo = (operador, pedido["empresa"], aparelho)
    antigo = (operador, pedido["empresa"], pedido["aparelho_anterior"])
    if novo == antigo or APARELHOS.get(novo) != "pendente" or APARELHOS.get(antigo) != "autorizado":
        return jsonify(resultado="Troca indisponivel"), 409

    # Transicao logica em memoria no teste. A persistencia transacional fica fora deste recorte.
    APARELHOS.update({novo: "autorizado", antigo: "revogado"})
    pedido["estado"] = "aguardando_retomada"
    session["recuperacao_id"] = pedido_id
    return jsonify(pedido=pedido_id, estado=pedido["estado"])


@app.after_request
def registrar_retomada(resposta):
    # Apenas a leitura bem-sucedida do relatorio esperado encerra o pedido do laboratorio.
    if request.method != "GET" or request.endpoint != "ler_relatorio" or resposta.status_code != 200:
        return resposta
    pedido = PEDIDOS.get(session.get("recuperacao_id"))
    if (pedido is not None
            and pedido["estado"] == "aguardando_retomada"
            and (request.view_args or {}).get("relatorio_id") == pedido["relatorio"]
            and session.get("operador_id") == pedido["operador"]
            and session.get("aparelho_id") == pedido["aparelho"]):
        pedido.update(estado="consumido", concluido_em=datetime.now(timezone.utc))
        session.pop("recuperacao_id", None)
    return resposta


def testar_verificacao(resultado, testar_consumo=False):
    pedido_id = "REC-001"
    operador = "operador-a"
    empresa = "empresa-a"
    novo = "a-novo"
    antigo = "a-antigo"
    pedido = {
        "operador": operador,
        "empresa": empresa,
        "aparelho": novo,
        "aparelho_anterior": antigo,
        "relatorio": "relatorio-a",
        "operacao": "recuperar-acesso",
        "estado": "pendente",
        "expira_em": datetime.now(timezone.utc) + timedelta(minutes=10),
    }
    chave = (pedido_id, operador, novo)
    anteriores = APARELHOS.copy()
    PEDIDOS[pedido_id] = pedido
    try:
        representante = app.test_client()
        with representante.session_transaction() as sessao:
            sessao["representante_id"] = "representante-a"
        aprovacao = representante.post(f"/recuperacoes/{pedido_id}/aprovacao")
        conferir(aprovacao.status_code == 200, "A aprovacao valida era pre-requisito do teste.")
        print(f"Aprovacao do representante: {aprovacao.status}")

        cliente_novo = app.test_client()
        cliente_antigo = app.test_client()
        preparar_sessao(cliente_novo, operador, novo)
        preparar_sessao(cliente_antigo, operador, antigo)
        sucesso = resultado == "sucesso"
        if sucesso:
            VERIFICACOES_SIMULADAS.add(chave)
        resposta = cliente_novo.post(f"/recuperacoes/{pedido_id}/verificacao")
        estado_esperado = "aguardando_retomada" if sucesso else "aprovado_aguardando_verificacao"
        conferir(resposta.status_code == (200 if sucesso else 403), "Resultado de verificacao inesperado.")
        conferir(pedido["estado"] == estado_esperado, "Estado do pedido incorreto.")
        print(f'Verificacao simulada: {resposta.status}\nEstado antes da leitura: {pedido["estado"]}')
        if not sucesso:
            conferir(APARELHOS == anteriores, "Uma verificacao sem sucesso alterou os aparelhos.")

        corpo_relatorio = "Relatorio A - Empresa A"
        novo_leitura = cliente_novo.get("/relatorios/relatorio-a")
        antigo_leitura = cliente_antigo.get("/relatorios/relatorio-a")
        permitida, negada = (novo_leitura, antigo_leitura) if sucesso else (antigo_leitura, novo_leitura)
        conferir(permitida.status_code == 200 and permitida.get_data(as_text=True) == corpo_relatorio,
                 "O aparelho autorizado deveria receber o relatorio.")
        conferir(negada.status_code == 403 and negada.get_data(as_text=True) == "Leitura negada.",
                 "O aparelho bloqueado deveria receber apenas a negativa.")

        # A verificacao libera a retomada. Se ela passou, a leitura no celular novo consome o pedido.
        print(f"Celular novo: {APARELHOS[(operador, empresa, novo)]} | leitura {novo_leitura.status}")
        print(f"Celular antigo: {APARELHOS[(operador, empresa, antigo)]} | leitura {antigo_leitura.status}")
        estado_final = "consumido" if sucesso else estado_esperado
        conferir(pedido["estado"] == estado_final,
                 "A leitura no novo deveria encerrar o pedido." if sucesso else "A leitura alterou o pedido sem verificacao.")
        print(f'Estado depois da leitura: {pedido["estado"]}')
        print("PASSOU - decisao de acesso coerente com a verificacao.")
        if testar_consumo:
            estado_dos_aparelhos = APARELHOS.copy()
            conclusao = pedido["concluido_em"]
            repeticao = cliente_novo.post(f"/recuperacoes/{pedido_id}/verificacao")
            conferir(repeticao.status_code == 409, "A solicitação consumida deveria ser recusada.")
            conferir(pedido["estado"] == "consumido" and pedido["concluido_em"] == conclusao
                     and APARELHOS == estado_dos_aparelhos, "A repeticao alterou a conclusao ou os aparelhos.")
            print(f"Segunda tentativa na REC-001: {repeticao.status}")
            print("PASSOU - pedido consumido, sem nova troca de aparelho.")
    finally:
        VERIFICACOES_SIMULADAS.discard(chave)
        PEDIDOS.pop(pedido_id, None)
        APARELHOS.clear()
        APARELHOS.update(anteriores)


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--resultado", choices=("falha", "sucesso"), default="falha")
    parser.add_argument("--testar-consumo", action="store_true")
    args = parser.parse_args()
    if args.testar_consumo and args.resultado != "sucesso":
        parser.error("--testar-consumo exige --resultado sucesso")
    testar_verificacao(args.resultado, args.testar_consumo)
