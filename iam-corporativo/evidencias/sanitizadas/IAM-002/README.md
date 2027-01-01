# As permissões de Gabriela acompanham a nova área?

**Sim. Ela perdeu a leitura de Suporte, ganhou a do Financeiro e continuou sem poder criar arquivos.** Além do cadastro e dos grupos, testei o que ela conseguia fazer em cada pasta. O caso foi fechado em 28/09/2026.

| Gabriela, EMP0007 | Antes, em Suporte, e depois da mudança |
|---|---|
| Ler a pasta de Suporte | [Antes](06-conexao-gabriela-leitura-permitida.png): permitido<br>[Depois](16-suporte-leitura-negada.png): **negado** |
| Ler a pasta do Financeiro | Antes: não testado<br>[Depois](18-financeiro-leitura-permitida.png): **permitido** |
| Criar arquivo na pasta da área | [Antes](07-criacao-arquivo-negada.png), em Suporte: negado<br>[Depois](19-financeiro-criacao-negada.png), no Financeiro: **negado** |
| Grupo no AD | [Antes](13-gabriela-ad-antes-mover-2026-09-28.png): `GG_SUP_TICKET`<br>[Depois](17-ad-cadastro-grupos-finais.png): `GG_FIN_READ` |
| Grupo no Entra | Antes: `GG_SUP_TICKET`<br>Depois: `GG_FIN_READ`, na [auditoria](22-auditoria-entra-mover.md) e na [lista final](21-entra-grupos-finais.png) |
| Cadastro, contra o RH | Antes: Suporte<br>Depois: seis verificações conformes, na [comparação final](23-comparacao-final.md) |

**Por que testar a pasta antiga.** O risco de quem muda de área é acumular acesso. Se eu conferisse só o grupo novo, a leitura de Suporte poderia continuar sem ninguém notar. A criação negada mostra o **menor privilégio**: ela recebeu leitura, e nada além disso.

**O que quase passou.** De manhã, cargo, departamento e grupos estavam certos, mas a conta continuava na unidade organizacional (OU) de Suporte. A análise do inventário mostrou a diferença. Movi a conta às 16:23 e [repeti os testes](#complemento-ou), com o mesmo resultado.

## Trilha completa das provas

As etapas estão em ordem. Os números são os dos arquivos.

<a id="preparacao-suporte"></a>
<a id="preparação-histórica--22-e-2309"></a>
<a id="1-preparação-do-acesso-de-suporte--22092026"></a>

<details>
<summary>1. Preparação do acesso de Suporte · 22/09</summary>

Cadeia observada: `gabriela.santos → GG_SUP_TICKET → DL_SUP_TICKET_READ → SuporteLab`, recurso fictício. Horários abaixo em UTC−03:00.

Prova e o que demonstra:

- [01 — Cadastro AD](01-gabriela-estado-inicial-ad.png)<br>EMP0007, Analista de Suporte, OU Suporte, Enabled=True e pwdLastSet=0.
- [02 — Grupo global](02-grupo-global-suporte.png)<br>GG_SUP_TICKET, Global/Security, com Gabriela.
- [03 — Associação GG/DL](03-associacao-gg-dl.png)<br>11:26:08: Gabriela no GG e GG na DL.
- [04 — NTFS e SMB](04-acl-ntfs-e-compartilhamento.png)<br>11:35:49: DL com ReadAndExecute/Synchronize no NTFS e Read no compartilhamento; SYSTEM/Administrators com FullControl.
- [05 — Ajuste de senha](05-ajuste-troca-obrigatoria-senha.png)<br>Troca obrigatória desmarcada na tela; alteração informada pelo operador.
- [06 — Leitura permitida](06-conexao-gabriela-leitura-permitida.png)<br>11:57:15: conexões inicialmente vazias, conexão como Gabriela e arquivo lido.
- [07 — Criação negada](07-criacao-arquivo-negada.png)<br>11:58:50: New-Item retorna PermissionDenied/UnauthorizedAccessException.

</details>

<a id="conferencias-anteriores"></a>
<a id="2-conferências-ainda-em-suporte--23092026"></a>

<details>
<summary>2. Conferência ainda em Suporte · 23/09</summary>

| Prova | O que demonstra |
|---|---|
| [08 — Cadastro e grupos diretos AD](08-gabriela-ad-grupos-diretos-2026-09-23.png) | 11:19:12: EMP0007, Enabled=True, Suporte/Analista de Suporte, ObjectGUID e GG_SUP_TICKET em MemberOf. |
| [09–11 — Entra e comparações anteriores](09-11-referencias-antes-mover.md) | GG_SUP_TICKET na captura; habilitação e departamento conformes nos CSVs de 22 e 23/09. |

</details>

<a id="mudanca-e-estado-anterior"></a>
<a id="3-mudança-de-rh-e-estado-anterior--28092026"></a>

<details>
<summary>3. Mudança no RH e estado anterior · 28/09</summary>

| Prova | O que demonstra |
|---|---|
| [12 — RH vigente em 28/09: recorte e arquivo completo](12-fonte-rh-mover-2026-09-28.md) | Gabriela: Analista Financeiro, Financeiro, gestor Carlos Lima; EMP0007, admissão e status ATIVO preservados. |
| [13 — Antes no AD](13-gabriela-ad-antes-mover-2026-09-28.png) | 11:01:02: EMP0007, Enabled=True, Suporte/Analista de Suporte. Gabriela em GG_SUP_TICKET; GG_FIN_READ retorna somente Felipe. |
| [14 — Antes no Entra](14-gabriela-entra-antes-mover-2026-09-28.png) | Relógio 11:08: EMP0007, Member, Enabled=Yes, Suporte/Analista de Suporte, sincronização local=No. Não mostra grupos. |

Regra: retirar GG_SUP_TICKET e conceder GG_FIN_READ; [fundamento e matriz consolidada de 29/09](../../../operacao-itsm/fila-de-tickets.md#iam-002-regra-acesso). Decisão simulada registrada com **horário fictício de 10:53**, sem evento real de aprovação auditada. Reversão prevista no ticket, não executada.

</details>

<a id="execução-e-fechamento--2809"></a>
<a id="execucao-ad"></a>
<a id="4-alteração-e-testes-no-ad--28092026"></a>

<details>
<summary>4. Alteração e testes no AD · 28/09</summary>

**Critério de aceite.** A mudança exige retirar a leitura de Suporte, permitir a leitura financeira e impedir a criação de arquivos. Conferir apenas o novo grupo deixaria o acesso antigo e o excesso de permissão sem teste.

| Prova | O que demonstra — UTC−03:00 |
|---|---|
| [15 — Remoção de Suporte](15-ad-remocao-suporte.png) | 11:33:46: GabrielaPresente=False, GG_SUP_TICKET sem membros no AD. |
| [16 — Suporte negado](16-suporte-leitura-negada.png) | 11:36:50: conexão como Gabriela aceita, leitura negada. `/delete` retornou 2250, sem confirmar desconexão anterior. |
| [17 — Cadastro e grupos finais](17-ad-cadastro-grupos-finais.png) | 11:42:55: mesma identidade, Financeiro/Analista Financeiro, Suporte=False e Financeiro=True. |
| [18 — Leitura financeira](18-financeiro-leitura-permitida.png) | 11:52:39: net use inicialmente vazio, conexão como Gabriela e conteúdo lido. |
| [19 — Criação negada](19-financeiro-criacao-negada.png) | 11:54:34: criação no compartilhamento financeiro negada. |

</details>

<a id="execucao-entra"></a>
<a id="5-alteração-e-conferência-no-entra--28092026"></a>

<details>
<summary>5. Alteração e conferência no Entra · 28/09</summary>

| Prova | O que demonstra — UTC−03:00 |
|---|---|
| [22 — Auditoria](22-auditoria-entra-mover.md) | 11:56:12: remoção de Suporte; 11:58:04: cadastro; 11:58:42: inclusão em Financeiro. Todos success. |
| [20 — Perfil final](20-entra-cadastro-final.png) | Relógio 12:00: mesma conta, EMP0007, Financeiro/Analista Financeiro e Enabled=Yes. |
| [21 — Grupos finais](21-entra-grupos-finais.png) | Relógio 12:01: GG_FIN_READ na lista sem filtro. |
| [23 — Conferência final](23-comparacao-final.md) | RH/regra × cadastro e membros Entra: seis verificações conformes. Explica fontes, método, resultado e limites; identifica separadamente as comparações PowerShell de cadastro/grupos. |

Se a prévia da prova 23 apresentar erro ao abrir, [ler o mesmo arquivo em texto](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/raw/refs/heads/main/iam-corporativo/evidencias/sanitizadas/IAM-002/23-comparacao-final.md).

</details>

<a id="complemento-ou"></a>
<a id="complemento--movimentação-de-ou-em-2809"></a>
<a id="6-complemento-de-ou-e-retestes--28092026-à-tarde"></a>

<details>
<summary>6. Correção da OU e novos testes · 28/09, à tarde</summary>

**Origem:** a análise do inventário AD de 15:52:51 encontrou Gabriela em Financeiro, mas ainda em OU Suporte. A decisão de 16:14 definiu alinhar a OU. A comparação cadastral inicial não avaliava OU automaticamente; o achado veio da análise do `DistinguishedName`. [Origem e método da conferência](29-conferencia-ou-ad.md).

| Prova | O que demonstra — UTC−03:00 |
|---|---|
| [24 — Antes](24-ad-ou-suporte-antes.png) | 16:20:03: departamento Financeiro, objeto em OU Suporte, GG_FIN_READ. |
| [25 — Depois](25-ad-ou-financeiro-depois.png) | 16:23:08: OU Financeiro; mesmo GUID, EMP0007, cargo e grupo. |
| [26 — Leitura financeira](26-ou-financeiro-leitura-permitida.png) | 16:29:16: conexão como Gabriela aceita e arquivo lido. |
| [27 — Criação negada](27-ou-financeiro-criacao-negada.png) | 16:31:32: criação no recurso financeiro negada. |
| [28 — Suporte negado](28-ou-financeiro-suporte-negado.png) | 16:35:30: leitura do chamado negada. |
| [29 — Comparação posterior da OU](29-conferencia-ou-ad.md) | Coleta de 16:59:31 comparada à de 15:52:51 em PowerShell: DN em OU Financeiro, identidade e demais campos preservados. Recorte documental de Gabriela, referente a 28/09. |

</details>

<a id="limites-e-origem"></a>

<details>
<summary>Limites e origem</summary>

- AD e Entra independentes. No Entra foram verificados cadastro e grupos, sem teste de aplicação ou de todas as sessões/atribuições. MemberOf não expande grupos aninhados nem inclui o grupo primário.
- Testes de escrita verificam criação, sem alteração/exclusão. Pela rede, SMB e NTFS atuam juntos; as capturas não isolam a camada da recusa nem auditam todos os arquivos filhos.
- Em 22/09, caminho físico informado: `C:\IAM-Lab\Chamados-Suporte`; teste: `\\192.168.21.10\SuporteLab\chamado-teste.txt`. A prova 04 não mostra o valor da variável de caminho nem o mapeamento SMB. A prova 05 não confirma salvamento, troca de senha ou bloqueio anterior; a autenticação posterior funcionou.
- Provas 02 e 05 sem horário interno. No AD, os horários vêm de Get-Date, junto às consultas e aos testes. No Entra, as provas 14, 20 e 21 usam o relógio da estação, e a 22 usa os horários dos eventos. As datas 22/09 exibidas em campos da prova 14 não datam a coleta.
- A movimentação de OU é demonstrada pelas consultas antes/depois, sem captura do comando. Não foram verificadas GPOs ou ACLs de delegação. A sequência completa de encerramento de conexões não foi capturada; 28 não repete a identidade da conexão.
- Originais, nomes de origem e hashes preservados na área privada; imagens sem edição. [RH completo utilizado no Mover](../fontes-rh/rh-2026-09-28-mover.csv), conforme a cópia histórica preservada com o inventário, anterior à revisão do prazo de Diego.

</details>

**Continue:** [ticket IAM-002](../../../operacao-itsm/fila-de-tickets.md#iam-002) · [os scripts de comparação](../../../automacao/IAM-002/README.md) · [o desligamento de Carla](../IAM-003/README.md) · [voltar ao portfólio](../../../../README.md#iam-corporativo)
