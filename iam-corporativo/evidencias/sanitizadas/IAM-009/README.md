# Tirar o grupo corta a leitura com a conexão aberta?

**Não. A leitura só foi negada depois de reconectar.** Felipe saiu do grupo financeiro e continuou lendo o arquivo pela conexão que já estava aberta. Na conexão seguinte, o servidor o reconheceu e negou a leitura.

<a id="antes"></a>
<a id="retirada"></a>
<a id="reconexao"></a>
<a id="restauracao"></a>

| Horário em 17/09/2026 | Situação de Felipe | Lê o arquivo? | Prova |
|---|---|---|---|
| 11:55:20 | No grupo `GG_FIN_READ`, conectado | Sim | [Conexão e leitura](02-conexao-felipe-leitura-permitida.png) |
| 12:06:10 | Fora do grupo, conexão mantida | Ainda não testado | [Grupo sem Felipe](03-felipe-ausente-do-grupo.png) |
| 12:07:07 | Fora do grupo, **mesma conexão** | **Sim** | [Leitura após a retirada](04-leitura-permitida-apos-remocao.png) |
| 12:10:22 | Fora do grupo, **nova conexão** | **Não** | [Reconexão e recusa](05-reconexao-leitura-negada.png) |
| 12:16:59 | De volta ao grupo, nova conexão | Sim | [Grupo restaurado](06-grupo-restaurado-leitura-permitida.png) |

**O que isso muda em um desligamento.** Retirar o grupo não garante que o acesso acabou. É preciso encerrar a conexão e testar a leitura. Se eu tivesse conferido só o grupo, a leitura das 12:07 passaria despercebida.

**Por que acontece.** A explicação compatível é que a conexão mantém a autorização carregada na entrada. Não inspecionei o token, então ela continua como hipótese. Na aplicação do CIAM-001, a escolha foi outra: o Flask consulta o vínculo [a cada leitura](../../../../00-CIAM-001/04-engenharia-iam-ciam/autorizacao-por-empresa.md#vinculo), e a retirada vale na leitura seguinte.

<a id="o-que-a-sequência-permite-concluir"></a>
<a id="origem-e-limites"></a>

<details>
<summary>Origem das capturas e limites</summary>

- Horários em UTC−03:00, exibidos junto aos comandos. O [estado inicial](01-grupo-e-compartilhamento-iniciais.png), às 11:51:53, mostra Felipe no grupo e a pasta RelatoriosFin.
- O [ticket](../../../operacao-itsm/fila-de-tickets.md#iam-009) inclui uma aprovação simulada às 11:50. Esse horário é fictício.
- Na prova das 12:10:22, `/delete` informa que a conexão não foi encontrada (2250). A lista vazia e a reconexão estão visíveis, e a desconexão anterior não está. A conexão SMB aceita ali não significa autorização para ler.
- O grupo foi restaurado às 12:12:19. A leitura das 12:16:59 veio depois de desconectar e reconectar.
- `Get-Date` registra o relógio perto do teste, e não o instante auditado de cada operação. A retirada é sustentada pelo estado posterior e pelo relato, sem evento de auditoria anexado.
- O operador informou que manteve a conexão às 12:07:07. O token, o protocolo e o inventário completo das sessões não foram coletados, então o resultado não vale para toda aplicação.
- Capturas sem edição. Senhas foram digitadas de forma oculta. O IP privado do laboratório foi mantido como contexto.

</details>

**Continue:** [outros problemas de acesso](../../../investigacao-iam.md#retirada) · [voltar ao portfólio](../../../../README.md#iam-corporativo)
