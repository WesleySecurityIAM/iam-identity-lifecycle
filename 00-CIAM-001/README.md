# Qual regra e qual teste protegem cada tela?

CIAM-001 · **O caso completo, do pedido ao relatório aberto**

**Cada etapa tem uma tela que orienta e uma regra testada que protege.** Se um texto mudar, é aqui que se vê o que precisa continuar valendo.

<a id="produto--qual-problema-investigar-primeiro"></a>
<a id="ciam-001--do-pedido-à-primeira-leitura-no-celular-novo"></a>
<a id="problema-e-hipótese"></a>
<a id="1-o-operador-pede-ajuda-no-celular-novo"></a>
<a id="evoluir-a-jornada--de-quem-é-a-vez-em-cada-momento"></a>
<a id="evoluir-a-jornada--de-quem-é-a-vez-em-cada-etapa"></a>

<a id="do-pedido-ao-relatório-aberto"></a>

## O que protege cada etapa?

**1. Aprovação · a vez é do representante**

- **A tela diz** [quem aprova e onde](01-produto-e-experiencia/prototipo/README.md#espera).
- **O servidor confere** [se ele ainda pode aprovar](04-engenharia-iam-ciam/alcada-na-confirmacao.md), em 4 testes.

**2. Verificação · a vez é do operador**

- **A tela diz** [que falta confirmar a identidade](01-produto-e-experiencia/prototipo/README.md#aprovado).
- **O servidor confere** [a verificação daquele pedido](04-engenharia-iam-ciam/recuperacao-e-uso-unico.md#verificacao), em 2 testes.

**3. Acesso · a vez é do operador**

- **A tela mostra** [um de três finais](01-produto-e-experiencia/prototipo/README.md#desfechos).
- **O servidor confere** [o vínculo com a empresa](04-engenharia-iam-ciam/autorizacao-por-empresa.md) e [o celular](04-engenharia-iam-ciam/troca-de-aparelho.md), em 5 testes.

**4. Depois do acesso · o pedido acabou**

- **A tela diz** que o relatório abriu no celular novo.
- **O servidor confere** [que o pedido não vale outra vez](04-engenharia-iam-ciam/recuperacao-e-uso-unico.md#dois-testes-de-uso-indevido), em 1 teste.

<a id="engenharia--qual-regra-protege-cada-etapa"></a>
<a id="próxima-verificação-de-engenharia"></a>
<a id="critérios-de-aceite-e-provas"></a>
<a id="4-como-conferir-o-que-foi-provado"></a>
<a id="o-que-está-provado-e-o-que-continua-em-aberto"></a>

## O que já está provado, e o que falta?

**Cada parte passou nos próprios testes. Falta provar a recuperação inteira, com pessoas e com tudo conectado.**

- **As telas:** passaram em [30 percursos automáticos](01-produto-e-experiencia/prototipo/README.md#validacao-tecnica). Falta ver se uma pessoa entende sem ajuda.
- **O login:** passou em [sete testes no navegador](04-engenharia-iam-ciam/login-keycloak/README.md#resultados-no-navegador). Falta ver se a mensagem de recusa fica clara para outras pessoas.
- **As regras:** passaram em [12 testes que qualquer pessoa pode repetir](04-engenharia-iam-ciam/testes-de-acesso/README.md). Falta rodar todos com o login e o celular conectados.

São exercícios separados, com pessoas e empresas fictícias. Um não comprova o outro.

<a id="investigar--o-que-conferir-com-a-engenharia-em-cada-caso"></a>
<a id="acompanhar-indicadores--quantos-recuperaram-o-acesso"></a>
<a id="discovery-e-delivery--como-uma-observação-vira-mudança"></a>
<a id="como-saber-se-a-mudança-ajudou"></a>
<a id="onde-o-pedido-parou"></a>
<a id="investigar--onde-o-pedido-parou"></a>
<a id="dispositivos-pj"></a>
<a id="2-a-empresa-aprova-e-o-operador-volta-ao-celular"></a>
<a id="3-o-relatório-ainda-não-abriu"></a>
<a id="indicadores-da-jornada"></a>
<a id="próximos-testes-da-jornada-pj"></a>
<a id="discovery-e-delivery"></a>
<a id="discovery-e-delivery--da-observação-à-mudança"></a>
<a id="acompanhar-melhoria"></a>
<a id="6-como-eu-saberia-se-a-mudança-ajudou"></a>
<a id="próximas-verificações"></a>
<a id="roteiro-das-provas"></a>
<a id="5-qual-evidência-falta-para-escolher-a-próxima-melhoria"></a>
<a id="referências-públicas-e-escolhas-do-laboratório"></a>

[Voltar ao portfólio](../README.md#recuperacao-pj)
