"""Propósito: abrir o relatório só para a pessoa certa, da empresa certa e no celular certo."""
from argparse import ArgumentParser
from copy import deepcopy
from secrets import token_hex

from flask import Flask, Response, g, session

app = Flask(__name__)
app.config.update(TESTING=True, SECRET_KEY=token_hex(32))

LEITORES = {"operador-a", "operador-b"}
VINCULOS = {("operador-a", "empresa-a"): True, ("operador-b", "empresa-b"): True}
APARELHOS = {
    ("operador-a", "empresa-a", "a-antigo"): "autorizado",
    ("operador-a", "empresa-a", "a-novo"): "pendente",
    ("operador-b", "empresa-b", "b-conhecido"): "autorizado",
}
APARELHO_CONHECIDO = {"operador-a": "a-antigo", "operador-b": "b-conhecido"}
RELATORIOS = {
    "relatorio-a": {"empresa": "empresa-a", "conteudo": "Relatorio A - Empresa A"},
    "relatorio-b": {"empresa": "empresa-b", "conteudo": "Relatorio B - Empresa B"},
}


@app.get("/relatorios/<relatorio_id>")
def ler_relatorio(relatorio_id):
    operador = session.get("operador_id")
    if operador is None:
        return Response("Entre para consultar.", status=401, mimetype="text/plain")

    relatorio = RELATORIOS.get(relatorio_id)
    if relatorio is None:
        return Response("Relatorio nao encontrado.", status=404, mimetype="text/plain")

    vinculo_ativo = VINCULOS.get((operador, relatorio["empresa"]), False)
    if operador not in LEITORES or not vinculo_ativo:
        # Motivo interno da requisição, nunca incluído na resposta ao operador.
        g.motivo = "sem_permissao" if operador not in LEITORES else "vinculo_ausente_ou_inativo"
        return Response("Leitura negada.", status=403, mimetype="text/plain")

    chave_aparelho = (operador, relatorio["empresa"], session.get("aparelho_id"))
    if APARELHOS.get(chave_aparelho) != "autorizado":
        g.motivo = "aparelho_sem_autorizacao"
        return Response("Leitura negada.", status=403, mimetype="text/plain")

    g.motivo = "leitura_permitida"
    return Response(relatorio["conteudo"], mimetype="text/plain")


def ler_e_conferir(cliente, caminho, motivo):
    # Executar no contexto do cliente de testes para consultar g após o GET.
    cadastros = (LEITORES, VINCULOS, APARELHOS, RELATORIOS)
    antes = deepcopy(cadastros)
    resposta = cliente.get(caminho)
    if g.get("motivo") != motivo or cadastros != antes:
        raise SystemExit("Falhou. Motivo inesperado ou cadastro alterado na leitura.")
    print(f"Decisao interna: {g.motivo} | cadastros preservados")
    return resposta


def testar_leitura(operador, empresa):
    operador_id = f"operador-{operador.lower()}"
    relatorio_id = f"relatorio-{empresa.lower()}"
    if operador == empresa:
        status_esperado = 200
        corpo_esperado = f"Relatorio {empresa} - Empresa {empresa}"
    else:
        status_esperado = 403
        corpo_esperado = "Leitura negada."

    with app.test_client() as cliente:
        # A identidade fictícia é preparada apenas no cliente de testes.
        with cliente.session_transaction() as sessao:
            sessao["operador_id"] = operador_id
            sessao["aparelho_id"] = APARELHO_CONHECIDO[operador_id]

        caminho = f"/relatorios/{relatorio_id}"
        motivo = "leitura_permitida" if operador == empresa else "vinculo_ausente_ou_inativo"
        resposta = ler_e_conferir(cliente, caminho, motivo)
        conteudo = resposta.get_data(as_text=True)
        print(f"GET {caminho} -> {resposta.status}")
        print(conteudo)
        if resposta.status_code != status_esperado or conteudo != corpo_esperado:
            raise SystemExit(f"Falhou. Era esperado {status_esperado} com o corpo previsto.")

    if status_esperado == 403:
        print(f"PASSOU - Operador {operador} teve a leitura negada sem receber o relatorio.")
    else:
        print(f"PASSOU - Operador {operador} leu o relatorio da Empresa {empresa}.")


def retestar_vinculo_operador_a():
    chave_vinculo = ("operador-a", "empresa-a")
    caminho = "/relatorios/relatorio-a"
    with app.test_client() as cliente:
        with cliente.session_transaction() as sessao:
            sessao["operador_id"] = "operador-a"
            sessao["aparelho_id"] = APARELHO_CONHECIDO["operador-a"]

        antes = ler_e_conferir(cliente, caminho, "leitura_permitida")
        print(f"Antes da inativacao: {antes.status}")
        print(antes.get_data(as_text=True))
        if antes.status_code != 200 or antes.get_data(as_text=True) != "Relatorio A - Empresa A":
            raise SystemExit("Falhou. A leitura inicial deveria retornar o Relatorio A.")

        vinculo_original = VINCULOS[chave_vinculo]
        try:
            VINCULOS[chave_vinculo] = False
            depois = ler_e_conferir(cliente, caminho, "vinculo_ausente_ou_inativo")
            print(f"Depois da inativacao: {depois.status}")
            print(depois.get_data(as_text=True))
            if depois.status_code != 403 or depois.get_data(as_text=True) != "Leitura negada.":
                raise SystemExit("Falhou. A leitura deveria ser negada sem retornar o relatorio.")
            if session.get("operador_id") != "operador-a":
                raise SystemExit("Falhou. A identidade da sessao mudou durante o reteste.")
            print("PASSOU - Mesma sessao, vinculo inativo e relatorio protegido.")
        finally:
            VINCULOS[chave_vinculo] = vinculo_original


def preparar_sessao(cliente, operador, aparelho):
    # O laboratório simula a identificação do aparelho. O estado fica no servidor.
    with cliente.session_transaction() as sessao:
        sessao["operador_id"] = operador
        sessao["aparelho_id"] = aparelho


def testar_aparelhos():
    caminho = "/relatorios/relatorio-a"
    novo = ("operador-a", "empresa-a", "a-novo")
    antigo = ("operador-a", "empresa-a", "a-antigo")
    celular_novo = app.test_client()
    celular_antigo = app.test_client()
    preparar_sessao(celular_novo, novo[0], novo[2])
    preparar_sessao(celular_antigo, antigo[0], antigo[2])
    estados_anteriores = APARELHOS.copy()
    try:
        conferir_leitura(celular_novo, caminho, "Novo pendente", 403)
        conferir_leitura(celular_antigo, caminho, "Antigo ainda autorizado", 200)
        nome_cookie = app.config["SESSION_COOKIE_NAME"]
        cookie_antes = celular_antigo.get_cookie(nome_cookie)
        if cookie_antes is None:
            raise SystemExit("Falhou. Sessao do aparelho antigo ausente antes da revogacao.")

        # Representa as transições no cadastro. Aprovação e verificação são modeladas.
        APARELHOS[novo] = "autorizado"
        APARELHOS[antigo] = "revogado"
        conferir_leitura(celular_novo, caminho, "Novo autorizado", 200)
        conferir_leitura(celular_antigo, caminho, "Antigo revogado, mesma sessao", 403)
        cookie_depois = celular_antigo.get_cookie(nome_cookie)
        if cookie_depois is None or cookie_antes.value != cookie_depois.value:
            raise SystemExit("Falhou. Cookie da sessao do aparelho antigo mudou.")
        print("PASSOU - Mesmo cookie de sessao antes e depois da revogacao.")
    finally:
        APARELHOS.clear()
        APARELHOS.update(estados_anteriores)


def conferir_leitura(cliente, caminho, etapa, status_esperado):
    motivo = "leitura_permitida" if status_esperado == 200 else "aparelho_sem_autorizacao"
    with cliente:
        resposta = ler_e_conferir(cliente, caminho, motivo)
    esperado = "Relatorio A - Empresa A" if status_esperado == 200 else "Leitura negada."
    print(f"{etapa}: {resposta.status} | {resposta.get_data(as_text=True)}")
    if resposta.status_code != status_esperado or resposta.get_data(as_text=True) != esperado:
        raise SystemExit(f"Falhou. Era esperado {status_esperado} com o corpo previsto.")


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--empresa", choices=("A", "B"), default="A")
    parser.add_argument("--operador", choices=("A", "B"))
    parser.add_argument("--retestar-vinculo", action="store_true")
    parser.add_argument("--testar-aparelhos", action="store_true")
    args = parser.parse_args()
    if args.testar_aparelhos:
        testar_aparelhos()
    elif args.retestar_vinculo:
        if args.empresa != "A" or args.operador not in (None, "A"):
            parser.error("--retestar-vinculo usa o Operador A e o Relatorio A")
        retestar_vinculo_operador_a()
    else:
        testar_leitura(args.operador or args.empresa, args.empresa)
