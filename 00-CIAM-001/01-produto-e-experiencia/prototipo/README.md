# Protótipo · O que fazer enquanto a empresa não aprova?

**[Baixar o protótipo interativo (ZIP)](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/raw/refs/heads/main/00-CIAM-001/01-produto-e-experiencia/prototipo/CIAM-001.zip)** · [Código HTML](index.html) · [Teste de compreensão](#teste)

Extraia o ZIP e abra `index.html` no navegador. Funciona sem instalação, servidor ou conta. Também é possível comparar as telas abaixo sem baixar nada.

<a id="espera"></a>

## Duas orientações para o mesmo pedido

O pedido está pendente nas duas versões. A primeira oferece “Continuar recuperação”. A proposta nomeia o responsável, indica o computador habilitado e oferece “Consultar andamento”. A regra de aprovação é a mesma.

| Versão inicial | Proposta para teste |
|:---:|:---:|
| <img src="inicial.png" width="285" alt="Pedido em análise. A liberação está pendente no canal da empresa. Botão Continuar recuperação."> | <img src="espera.png" width="285" alt="Aguardando liberação do representante em computador habilitado. Botão Consultar andamento."> |

### Como experimentar

1. Escolha um resultado e a versão da tela de espera. Toque em **Solicitar recuperação**. Consulte o pedido enquanto ainda está pendente.
2. Use **Simular aprovação externa** no painel. Em tela estreita, ele fica abaixo do celular. Consulte novamente o andamento.
3. Selecione **Continuar recuperação** e **Simular verificação**. Quando a verificação passar, tente **Abrir Relatório A**.

<a id="desfechos"></a>

## Três desfechos após a aprovação

| Acesso recuperado | Verificação sem sucesso | Leitura negada |
|:---:|:---:|:---:|
| <img src="retomada.png" width="235" alt="Relatório aberto. Acesso recuperado."> | <img src="falha.png" width="235" alt="Identidade sem confirmação. Tentar novamente."> | <img src="negada.png" width="235" alt="Relatório indisponível. Conferir permissão com a empresa."> |
| O relatório abriu no celular novo. | O celular continua bloqueado. | A identidade foi verificada, mas a leitura foi recusada. |

A terceira opção combina duas regras como hipótese. A retirada de vínculo entre a verificação e a primeira leitura ainda precisa de teste próprio no servidor.

<a id="teste"></a>

## Teste de compreensão · Pendente

No **Modo participante**, mostre a espera sem explicar os controles. Proponha a tarefa a uma pessoa por vez.

> Você trocou de celular e já pediu para voltar a acessar a empresa. Mostre o que faria agora.

Observe a primeira ação. Pergunte quem deve agir, em qual canal e como a pessoa saberá que o acesso voltou. Simule a aprovação com **Alt+A** e observe como ela retoma o pedido. Registre a versão, a ordem e a dificuldade, sem identificar participantes.

**Validação técnica da interface.** Os [30 percursos automatizados no Edge](teste-navegacao.cjs) combinaram duas versões, três desfechos e cinco larguras de tela (320, 390, 820, 1366 e 1440 px). Não houve erro de script nem requisição externa. Esse teste verifica navegação em computador. A interface não autentica pessoas, persiste pedidos ou se conecta ao Flask.

<details>
<summary>Como reproduzir só a verificação da interface</summary>

Na pasta que contém `index.html` e [teste-navegacao.cjs](teste-navegacao.cjs), com Node.js e Microsoft Edge instalados, execute em uma cópia local do repositório. O ZIP de demonstração inclui apenas a interface.

```sh
npm install --no-save --no-package-lock playwright@1.62.1
node teste-navegacao.cjs
```

A execução de referência usou Node.js 24.24.0. O teste confere as mensagens, a consulta sem aprovação, os dois caminhos de liberação, os desfechos e a largura da página.

</details>

[Critério para o reteste](../hipotese-e-reteste.md) · [Jornada](../README.md) · [CIAM-001](../../README.md) · [Portfólio](../../../README.md)
