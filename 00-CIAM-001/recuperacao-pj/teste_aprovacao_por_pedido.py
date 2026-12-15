"""Compara a aprovacao de dois pedidos locais com aparelhos ficticios."""
from datetime import datetime, timedelta, timezone

from primeiro_teste import APARELHOS, preparar_sessao
from teste_aprovacao import PEDIDOS, conferir
from teste_verificacao import VERIFICACOES_SIMULADAS, app


def testar_aprovacao_por_pedido():
    operador = "operador-a"
    empresa = "empresa-a"
    aparelho_um = "a-novo"
    aparelho_dois = "a-outro-novo"
    aparelho_antigo = "a-antigo"
    caminho_relatorio = "/relatorios/relatorio-a"
    prova_rec002 = ("REC-002", operador, aparelho_dois)
    aparelhos_anteriores = APARELHOS.copy()
    pedidos_anteriores = PEDIDOS.copy()
    verificacoes_anteriores = VERIFICACOES_SIMULADAS.copy()

    try:
        for pedido_id, aparelho in (("REC-001", aparelho_um), ("REC-002", aparelho_dois)):
            PEDIDOS[pedido_id] = {
                "operador": operador,
                "empresa": empresa,
                "aparelho": aparelho,
                "aparelho_anterior": aparelho_antigo,
                "relatorio": "relatorio-a",
                "operacao": "recuperar-acesso",
                "estado": "pendente",
                "expira_em": datetime.now(timezone.utc) + timedelta(minutes=10),
            }
            APARELHOS[operador, empresa, aparelho] = "pendente"

        representante = app.test_client()
        with representante.session_transaction() as sessao:
            sessao["representante_id"] = "representante-a"
        aprovacao_um = representante.post("/recuperacoes/REC-001/aprovacao")
        conferir(aprovacao_um.status_code == 200, "A aprovacao de REC-001 era o controle inicial.")
        print(f"Aprovacao da REC-001: {aprovacao_um.status}")

        cliente_rec002 = app.test_client()
        preparar_sessao(cliente_rec002, operador, aparelho_dois)
        # A prova simulada da REC-002 fica igual antes e depois da sua propria aprovacao.
        VERIFICACOES_SIMULADAS.add(prova_rec002)
        estados_antes = APARELHOS.copy()
        pedidos_antes = {pedido_id: PEDIDOS[pedido_id].copy() for pedido_id in ("REC-001", "REC-002")}

        primeira = cliente_rec002.post("/recuperacoes/REC-002/verificacao")
        leitura_negada = cliente_rec002.get(caminho_relatorio)
        conferir(primeira.status_code == 409 and primeira.get_json() == {"resultado": "Pedido indisponivel"},
                 "A REC-002 pendente deveria ser recusada.")
        conferir(leitura_negada.status_code == 403 and leitura_negada.get_data(as_text=True) == "Leitura negada.",
                 "O aparelho da REC-002 pendente nao deveria receber o relatorio.")
        conferir(APARELHOS == estados_antes and all(PEDIDOS[k] == v for k, v in pedidos_antes.items()),
                 "O teste recusado alterou os pedidos ou os aparelhos.")
        print(f"REC-002 sem aprovacao propria: {primeira.status} | leitura {leitura_negada.status}")
        print(f'Estado da REC-002: {PEDIDOS["REC-002"]["estado"]}')

        aprovacao_dois = representante.post("/recuperacoes/REC-002/aprovacao")
        conferir(aprovacao_dois.status_code == 200, "A aprovacao propria da REC-002 deveria passar.")
        segunda = cliente_rec002.post("/recuperacoes/REC-002/verificacao")
        leitura_permitida = cliente_rec002.get(caminho_relatorio)
        conferir(segunda.status_code == 200 and leitura_permitida.status_code == 200
                 and leitura_permitida.get_data(as_text=True) == "Relatorio A - Empresa A",
                 "A REC-002 com aprovacao propria deveria liberar a leitura.")
        conferir(PEDIDOS["REC-001"] == pedidos_antes["REC-001"]
                 and APARELHOS[operador, empresa, aparelho_um] == "pendente",
                 "A conclusao da REC-002 alterou a REC-001 ou seu aparelho.")
        conferir(PEDIDOS["REC-002"]["estado"] == "consumido", "A REC-002 deveria ficar consumida.")
        print(f"REC-002 com aprovacao propria: {segunda.status} | leitura {leitura_permitida.status}")
        print("PASSOU - cada pedido teve sua propria aprovacao.")
    finally:
        APARELHOS.clear()
        APARELHOS.update(aparelhos_anteriores)
        PEDIDOS.clear()
        PEDIDOS.update(pedidos_anteriores)
        VERIFICACOES_SIMULADAS.clear()
        VERIFICACOES_SIMULADAS.update(verificacoes_anteriores)


if __name__ == "__main__":
    testar_aprovacao_por_pedido()
