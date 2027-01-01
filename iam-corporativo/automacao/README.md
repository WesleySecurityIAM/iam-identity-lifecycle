# Onde está o código e o que dá para repetir?

**As regras de acesso estão em Python e Flask. As comparações entre RH, Active Directory e Entra estão em PowerShell.** Nenhum script concede ou retira acesso sozinho. Eles leem, comparam e apontam a diferença.

## O que roda com os arquivos públicos

- **As regras de acesso do cliente PJ respondem como previsto?**<br>[12 cenários do CIAM-001](../../00-CIAM-001/04-engenharia-iam-ciam/testes-de-acesso/README.md#como-reproduzir), repetidos a cada push<br>**Linguagem:** Python e Flask
- **A tela segue o fluxo em cinco larguras?**<br>[30 percursos do protótipo](../../00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#validacao-tecnica), repetidos a cada mudança<br>**Linguagem:** JavaScript e Playwright
- **Os grupos do AD batem com a regra?**<br>[Conferência final dos grupos](../evidencias/sanitizadas/IAM-010/conferencia-final-ad/README.md), com [Compare-FinalAdGroups.ps1](Compare-FinalAdGroups.ps1)<br>**Linguagem:** PowerShell
- **Uma pessoa acumula dois direitos incompatíveis?**<br>[Segregação de funções](SoD-001/README.md), com [cinco variações](Invoke-SoDLab.ps1), como pessoas e escopos diferentes<br>**Linguagem:** PowerShell
- **Que acessos sobram ou faltam?**<br>[Reconciliação sintética](#reconciliacao), com [Invoke-IamReconciliation.ps1](Invoke-IamReconciliation.ps1)<br>**Linguagem:** PowerShell
- **Os exemplos em PowerShell continuam funcionando?**<br>[Testes dos exemplos públicos](tests/test_public_examples.py)<br>**Linguagem:** Python

## O que depende do laboratório

- **O cadastro, o grupo e a unidade de Gabriela acompanharam a mudança?**<br>[Comparações do IAM-002](IAM-002/README.md)<br>**O que falta para repetir:** Inventários de 28/09, que são privados.
- **Os grupos por departamento batem com a regra de 28/09?**<br>[Compare-DepartmentMembership.ps1](Compare-DepartmentMembership.ps1)<br>**O que falta para repetir:** Os mesmos inventários. Cobre três grupos e é anterior à regra de TI.
- **Que contas, grupos e membros existem no AD agora?**<br>[Export-IamReviewSnapshot.ps1](Export-IamReviewSnapshot.ps1)<br>**O que falta para repetir:** A máquina virtual com o módulo do AD. Só consulta.
- **A rotina financeira faz só o que precisa?**<br>[Script da conta de serviço](IAM-005/README.md)<br>**O que falta para repetir:** A conta e as pastas preparadas na máquina virtual.
- **Quem pode ler o relatório corporativo?**<br>[Trecho da rota em Flask](../autenticacao-e-autorizacao/README.md#onde-o-servidor-decidiu)<br>**O que falta para repetir:** O registro da aplicação no Entra.

**Por que nada é corrigido sozinho.** A fonte de dados pode estar errada, incompleta ou desatualizada. Uma correção automática poderia tirar um acesso necessário ou dar um acesso indevido a muita gente de uma vez. A mudança passa por validação da fonte, aprovação do responsável e ticket.

**Próxima etapa.** Consultar o Microsoft Graph direto, em vez de ler arquivos exportados.

<a id="reconciliacao"></a>

## Exemplo completo · Que acessos sobram ou faltam?

O script compara o estado esperado, definido nele mesmo, com o arquivo [estado-final.csv](estado-final.csv). De cinco associações sintéticas, duas estavam certas e três viraram [exceções para revisar](excecoes.csv).

- **Associação:** `usr_ana.silva::GG_VPN_USERS`<br>**Situação:** Presente nos dois estados<br>**Ação:** Manter
- **Associação:** `svc_iam_report::GG_FIN_READ`<br>**Situação:** Presente nos dois estados<br>**Ação:** Manter
- **Associação:** `usr_ana.silva::GG_SUP_READ`<br>**Situação:** Somente no estado atual<br>**Ação:** Revisar possível remoção
- **Associação:** `usr_orphan01::GG_SUP_READ`<br>**Situação:** Somente no estado atual<br>**Ação:** Revisar possível remoção
- **Associação:** `usr_ana.silva::GG_FIN_READ`<br>**Situação:** Somente no estado esperado<br>**Ação:** Revisar possível concessão

Para repetir, na raiz do repositório:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File '.\iam-corporativo\automacao\Invoke-IamReconciliation.ps1'
```

A execução correta mostra `Relatorio criado`, confirma que nenhum acesso foi alterado e recria `excecoes.csv` com três registros.

<details>
<summary>Como a comparação funciona, entradas e erros</summary>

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

**Entrada.** `estado-final.csv` contém o estado atual:

- `conta`: identificador fictício da conta;
- `grupos`: grupos associados, separados por `|`.

Neste exercício, cada conta ocupa uma linha e tem pelo menos um grupo. Colunas ausentes, campos vazios, contas ou associações duplicadas tornam a entrada inválida. Fonte vazia não é tratada como ausência de acessos.

O estado esperado está definido no script para este cenário didático.

Os parâmetros opcionais `-Entrada` e `-Saida` permitem usar outros arquivos sem sobrescrever o exemplo. Entrada e saída devem ser diferentes. Se não houver exceções, a saída mantém apenas o cabeçalho.

Se a entrada estiver ausente, ilegível ou inválida, o script interrompe com erro e código de saída diferente de zero. Um relatório de execução anterior pode continuar na pasta. Não o use como resultado da execução que falhou.

</details>

<details>
<summary>Testes dos exemplos públicos</summary>

Verificados em Windows PowerShell 5.1 e PowerShell 7. Os [testes de comportamento](tests/test_public_examples.py) usam Python 3, sem bibliotecas adicionais, e cópias temporárias. Cobrem resultados válidos, colunas/campos inválidos, duplicidades, arquivo ausente e associações faltantes/excedentes.

```powershell
python '.\iam-corporativo\automacao\tests\test_public_examples.py' --powershell powershell.exe
python '.\iam-corporativo\automacao\tests\test_public_examples.py' --powershell pwsh
```

Cada comando exige a versão indicada instalada. Se a pasta temporária padrão tiver restrições, use `--temp-root` com uma pasta gravável. Os testes não consultam diretórios nem alteram as evidências.

</details>

<details>
<summary>Compatibilidade dos arquivos entre os comparadores</summary>

- **Exemplos públicos:** a reconciliação sintética usa o CSV incluído no repositório; o SoD lê as três entradas públicas `regra.json`, `acessos.csv` e `decisao.json`, descritas no [caso SoD-001](SoD-001/README.md). Os resultados esperados estão documentados.
- **Comparador de 28/09:** exige os arquivos históricos indicados no código. Em `associacoes-ad.csv`, espera `Grupo`, `ObjectGUID` e `ObjectClass`, sendo os dois últimos relativos ao membro.
- **Coletor de 29/09:** exporta `Grupo`, `GrupoGUID`, `Membro`, `MembroGUID` e `TipoMembro`. Essa saída não é entrada direta do comparador histórico: mudaram o formato e a matriz, que passou a incluir TI. Apenas renomear colunas não atualiza as regras.
- **Conferência final da v0.5:** a [parte de grupos e membros diretos](../evidencias/sanitizadas/IAM-010/conferencia-final-ad/README.md) pode ser reproduzida com recortes sanitizados dos originais e regra separada. As demais verificações cadastrais/operacionais continuam documentadas com fontes integrais privadas. O novo script não usa o formato do comparador histórico de 28/09.

</details>

**Limite.** Este exemplo é sintético, sem integração com RH, AD, Entra ou ferramenta de chamados. As comparações com exportações do laboratório estão nos casos de [Carla](../evidencias/sanitizadas/IAM-003/08-validacao-final.md), [Gabriela](../evidencias/sanitizadas/IAM-002/23-comparacao-final.md) e na [revisão de acessos](../evidencias/sanitizadas/IAM-010/07-comparacao-populacao-grupos.md).

**Continue:** [os casos de IAM corporativo](../README.md#iam-corporativo) · [voltar ao portfólio](../../README.md)
