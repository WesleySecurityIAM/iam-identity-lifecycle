# Reconciliação de acessos — estado esperado versus estado atual

Como detectar uma permissão que deveria ter sido retirada ou um acesso que deixou de acompanhar a função? Escolha o script pela pergunta e pela fonte de dados. A tabela distingue as comparações que podem ser repetidas com arquivos públicos das consultas que dependem do diretório do laboratório.

## Scripts e escopos da v0.5

| Script | Finalidade e limite |
|---|---|
| [Invoke-IamReconciliation.ps1](Invoke-IamReconciliation.ps1) | Exercício sintético com Compare-Object; detalhado abaixo. Não consulta os diretórios. |
| [IAM-002 — comparações do Mover de 28/09](IAM-002/README.md) | PowerShell para cadastro, associações departamentais e localização de Gabriela. Recortes de consulta com fontes, regras e resultados vinculados; processamento auxiliar do relatório identificado à parte. |
| [Compare-DepartmentMembership.ps1](Compare-DepartmentMembership.ps1) | Comparação histórica dos CSVs e matriz de 28/09, com três grupos departamentais. Não aplicar à matriz ampliada de TI sem adaptação. |
| [Compare-FinalAdGroups.ps1](Compare-FinalAdGroups.ps1) | Reprocessa o recorte público dos grupos AD de 29/09: nove grupos e oito associações. Valida entradas e compara esperado/observado. [Arquivos e comando](../evidencias/sanitizadas/IAM-010/conferencia-final-ad/README.md). |
| [SoD-001 — caso principal e relatórios](SoD-001/README.md) | Demonstração refeita: lê regra, direitos e decisão fictícios; gera JSON/HTML de Gabriela antes/depois. A navegação do caso usa somente as duas capturas atuais, identificadas como demonstração refeita. |
| [Export-IamReviewSnapshot.ps1](Export-IamReviewSnapshot.ps1) | Consulta contas AD, grupos GG/DL, membros diretos e tarefa IAM-005; exporta CSVs, estado da tarefa e manifesto. Executar na VM com módulo AD. Não altera o diretório nem calcula conformidade. [Resultado comparado](../evidencias/sanitizadas/IAM-010/17-conferencia-final-ad.md). |

As seções seguintes descrevem somente o primeiro exercício sintético. Os inventários integrais do laboratório permanecem privados.

### Reprodução e compatibilidade dos arquivos

- **Exemplos públicos:** a reconciliação sintética usa o CSV incluído no repositório; o SoD lê as três entradas públicas `regra.json`, `acessos.csv` e `decisao.json`, descritas no [caso SoD-001](SoD-001/README.md). Os resultados esperados estão documentados.
- **Comparador de 28/09:** exige os arquivos históricos indicados no código. Em `associacoes-ad.csv`, espera `Grupo`, `ObjectGUID` e `ObjectClass`, sendo os dois últimos relativos ao membro.
- **Coletor de 29/09:** exporta `Grupo`, `GrupoGUID`, `Membro`, `MembroGUID` e `TipoMembro`. Essa saída não é entrada direta do comparador histórico: mudaram o formato e a matriz, que passou a incluir TI. Apenas renomear colunas não atualiza as regras.
- **Conferência final da v0.5:** a [parte de grupos e membros diretos](../evidencias/sanitizadas/IAM-010/conferencia-final-ad/README.md) pode ser reproduzida com recortes sanitizados dos originais e regra separada. As demais verificações cadastrais/operacionais continuam documentadas com fontes integrais privadas. O novo script não usa o formato do comparador histórico de 28/09.

## Objetivo

Comparar associações atuais de contas e grupos com um estado esperado e gerar uma lista de exceções para análise.

## Dados do laboratório

Todos os dados são sintéticos. O cenário representa contas e grupos de segurança semelhantes aos encontrados em Windows Active Directory.

## Entrada

`estado-final.csv` contém o estado atual:

- `conta`: identificador fictício da conta;
- `grupos`: grupos associados, separados por `|`.

Neste exercício, cada conta ocupa uma linha e tem pelo menos um grupo. Colunas ausentes, campos vazios, contas ou associações duplicadas tornam a entrada inválida. Fonte vazia não é tratada como ausência de acessos.

O estado esperado está definido no script para este cenário didático.

## Como a comparação funciona

O `Import-Csv` transforma cada linha da entrada em um objeto do PowerShell com as propriedades `conta` e `grupos`.

Em seguida, o script transforma cada associação na chave `conta::grupo`. Isso permite comparar a relação completa, sem analisar conta e grupo separadamente.

O `Compare-Object` recebe:

- `ReferenceObject`: estado esperado;
- `DifferenceObject`: estado atual.

Os indicadores significam:

- `==`: associação presente nos dois estados;
- `=>`: associação presente somente no estado atual;
- `<=`: associação presente somente no estado esperado.

O script traduz esses indicadores para ações compreensíveis e exporta somente as diferenças que exigem análise.

## Resultado desta execução

| Associação | Situação | Ação |
|---|---|---|
| `usr_ana.silva::GG_VPN_USERS` | Presente nos dois estados | Manter |
| `svc_iam_report::GG_FIN_READ` | Presente nos dois estados | Manter |
| `usr_ana.silva::GG_SUP_READ` | Somente no estado atual | Revisar possível remoção |
| `usr_orphan01::GG_SUP_READ` | Somente no estado atual | Revisar possível remoção |
| `usr_ana.silva::GG_FIN_READ` | Somente no estado esperado | Revisar possível concessão |

Foram avaliadas cinco associações:

- duas estavam de acordo com o esperado;
- duas existiam somente no estado atual;
- uma existia somente no estado esperado.

O script gerou três exceções. Nenhuma concessão ou revogação foi executada automaticamente.

## Saída

`excecoes.csv` contém somente as três associações que precisam de investigação:

- duas possíveis remoções;
- uma possível concessão.

## Como reproduzir

Na raiz do repositório, execute:

```powershell
powershell.exe `
    -NoProfile `
    -ExecutionPolicy Bypass `
    -File '.\05-automacao\Invoke-IamReconciliation.ps1'
```

O script lê `estado-final.csv` e recria `excecoes.csv`.

Os parâmetros opcionais `-Entrada` e `-Saida` permitem usar outros arquivos sem sobrescrever o exemplo. Entrada e saída devem ser diferentes. Se não houver exceções, a saída mantém apenas o cabeçalho.

## Como saber que funcionou

A execução correta:

1. apresenta a mensagem `Relatorio criado`;
2. confirma que nenhum acesso foi alterado;
3. recria `excecoes.csv` com três registros.

A quantidade pode ser conferida com:

```powershell
Import-Csv '.\05-automacao\excecoes.csv' |
    Measure-Object
```

O resultado esperado para este cenário é `Count: 3`.

Se a entrada estiver ausente, ilegível ou inválida, o script interrompe com erro e código de saída não zero. Não cria um novo relatório nem altera acessos. Um relatório de execução anterior pode continuar na pasta; não o use como resultado da execução que falhou.

### Testes dos exemplos públicos

Verificados em Windows PowerShell 5.1 e PowerShell 7. Os [testes de comportamento](tests/test_public_examples.py) usam Python 3, sem bibliotecas adicionais, e cópias temporárias. Cobrem resultados válidos, colunas/campos inválidos, duplicidades, arquivo ausente e associações faltantes/excedentes.

```powershell
python '.\05-automacao\tests\test_public_examples.py' --powershell powershell.exe
python '.\05-automacao\tests\test_public_examples.py' --powershell pwsh
```

Cada comando exige a versão indicada instalada. Se a pasta temporária padrão tiver restrições, use `--temp-root` com uma pasta gravável. Os testes não consultam diretórios nem alteram as evidências.

## Por que nada é corrigido automaticamente

A fonte de dados pode estar incorreta, incompleta ou desatualizada. Automatizar a correção poderia remover um acesso necessário ou conceder um acesso indevido em escala.

Por isso, o script apenas detecta e reporta diferenças. Toda concessão ou revogação exige validação da fonte, aprovação do responsável e registro em ticket.

## Limitações

Este é um laboratório introdutório. O estado esperado está definido no script e não existe integração com RH, Active Directory, Microsoft Entra ou plataforma ITSM.

Em outros casos do portfólio, já existem comparações com fonte de RH e exportações reais do laboratório: [Leaver de Carla](../evidencias/sanitizadas/IAM-003/08-validacao-final.md) e [Mover de Gabriela](../evidencias/sanitizadas/IAM-002/23-comparacao-final.md). Elas não são resultados deste script sintético.

A evolução de 28/09 está no [comparador de população e grupos departamentais](Compare-DepartmentMembership.ps1), usado com exportações do laboratório no [IAM-010](../evidencias/sanitizadas/IAM-010/07-comparacao-populacao-grupos.md). Ele possui regras explícitas desta revisão, valida chaves e referências e sinaliza fontes incompletas; não calcula habilitação, expiração ou todos os acessos. É independente do exemplo sintético acima. Consulta direta por Microsoft Graph permanece uma etapa futura.
