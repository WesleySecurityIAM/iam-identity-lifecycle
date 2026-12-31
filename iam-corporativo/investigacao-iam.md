# Investigação técnica de IAM · Em que ponto o acesso mudou?

Começo pela operação que a pessoa tentou realizar. Identifico a conta, o recurso e o horário. Depois comparo a mudança administrativa com a resposta do sistema onde o acesso deveria funcionar.

Se a pessoa não entrou, [localize a etapa interrompida](#login). Se já entrou, [confira a regra de leitura](#leitura). Quando um direito muda, [verifique o efeito na sessão aberta](#retirada), [compare a permissão com a função atual](#ciclo) e [confirme se a alteração chegou ao destino](#controles).

<a id="login"></a>

## O login foi interrompido

**IAM-006 · Felipe.** Às 20:32:12 UTC, a [etapa de senha do evento C](evidencias/sanitizadas/IAM-006/EV-IAM-006-02-detalhes-autenticacao.md) teve êxito. O [evento de entrada correspondente](evidencias/sanitizadas/IAM-006/EV-IAM-006-01-eventos-50055.md) terminou com `50055`, por expiração. A redefinição administrativa anterior ainda não bastava para encerrar o caso.

A [linha do tempo](evidencias/sanitizadas/IAM-006/README.md#linha-do-tempo) liga a mudança de senha às [entradas posteriores](evidencias/sanitizadas/IAM-006/EV-IAM-006-04-login-posterior.md). Para confirmar o uso de MFA, o [IAM-007](evidencias/sanitizadas/IAM-007/README.md) separa cadastro, disponibilidade e uso do método.

<a id="leitura"></a>

## O login funcionou e a leitura foi recusada

**Entra ID e Flask.** [Isabela e Ana entraram e pediram o mesmo relatório](autenticacao-e-autorizacao/README.md#mesma-leitura-duas-decisões). Só Isabela recebeu o conteúdo. A [regra configurada na aplicação](autenticacao-e-autorizacao/README.md#como-a-regra-funciona-no-código) explica a diferença. Para um arquivo de rede, o [IAM-008](evidencias/sanitizadas/IAM-008/README.md) mostra como conferir os grupos e a permissão da pasta antes de conceder uma exceção.

<a id="retirada"></a>

## A permissão foi retirada. Quando a leitura parou?

Uma empresa precisa saber quando a retirada passou a proteger o recurso. Compare a conexão de arquivo de Felipe com a sessão do operador PJ. O objetivo é escolher o reteste que confirma o efeito para quem ainda estava conectado.

| Teste | Evidência no recurso | Conclusão possível |
|---|---|---|
| [IAM-009 · Arquivo via SMB](evidencias/sanitizadas/IAM-009/README.md#antes) | Após a retirada do grupo, [a conexão mantida ainda permitia ler](evidencias/sanitizadas/IAM-009/README.md#retirada). [Na reconexão](evidencias/sanitizadas/IAM-009/README.md#reconexao), a leitura falhou. | A mudança no diretório e o bloqueio observado ocorreram em momentos diferentes. O token não foi inspecionado. |
| [Relatório no Flask local, com o vínculo retirado](../00-CIAM-001/04-engenharia-iam-ciam/autorizacao-por-empresa.md#vinculo) | A leitura passou de `200` a `403` na mesma sessão simulada. | A [rota consulta o vínculo atual](../00-CIAM-001/04-engenharia-iam-ciam/testes-de-acesso/primeiro_teste.py#L35-L39) a cada leitura. |

Os testes usam sistemas e identidades diferentes. O que se compara é **como verificar a retirada no recurso**. No SMB, a [leitura foi repetida após restaurar o grupo](evidencias/sanitizadas/IAM-009/README.md#restauracao). No Flask, o teste restaura o cadastro sem repetir a leitura.

<a id="ciclo"></a>

## O acesso acompanha o ciclo de vida da pessoa?

- **Admissão.** Comparar a [entrada bloqueada de Ana](evidencias/sanitizadas/IAM-011/EV-IAM-011-04-entrada-bloqueada.md) com a [entrada após ativação e MFA](evidencias/sanitizadas/IAM-011/EV-IAM-011-06-entrada-positiva.md#entrada-positiva).
- **Mudança de área.** Conferir [três operações de Gabriela](evidencias/sanitizadas/IAM-002/README.md#execucao-ad). Leitura negada em Suporte, permitida no Financeiro e criação negada na nova área.
- **Desligamento.** Cruzar as [ações administrativas sobre a conta de Carla](evidencias/sanitizadas/IAM-003/README.md#execucao) com o [bloqueio de nova entrada](evidencias/sanitizadas/IAM-003/06-sign-in-bloqueado.md). O teste não atesta o fim de todas as sessões abertas.

<a id="controles"></a>

## Como conferir a sincronização e os controles de acesso?

- [Cloud Sync · falha e recuperação](evidencias/sanitizadas/PILOTO-HIBRIDO-AD-ENTRA/README.md#incidente-e-reteste) · Conferir o agente, o evento de atualização e o cargo no Entra após alterar e reverter o valor no AD.
- [IAM-010 · conferência dos grupos](evidencias/sanitizadas/IAM-010/conferencia-final-ad/README.md) · Reproduzir a comparação entre regra e coleta em PowerShell. [Segregação de funções](evidencias/sanitizadas/IAM-010/14-sod-resultado.md) verifica uma combinação de direitos em uma simulação separada.

[Todos os casos IAM](README.md#iam-corporativo) · [Engenharia de acesso de clientes](../00-CIAM-001/04-engenharia-iam-ciam/README.md) · [Portfólio](../README.md#iam-corporativo)
