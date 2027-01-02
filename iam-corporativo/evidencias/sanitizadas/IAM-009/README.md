# Tirar o grupo corta a leitura com a conexão aberta?

IAM corporativo · **Permissão em arquivo de rede**

**Não. A leitura só foi negada depois de reconectar.** Felipe saiu do grupo financeiro e continuou lendo o arquivo pela conexão que já estava aberta.

<a id="o-que-a-sequência-permite-concluir"></a>

## O que o teste mostrou?

**O mesmo arquivo, em quatro momentos de 17/09/2026:**

1. <a id="antes"></a>**11:55 · no grupo, conectado.** [Felipe leu o arquivo](02-conexao-felipe-leitura-permitida.png).
2. <a id="retirada"></a>**12:07 · fora do grupo, na mesma conexão.** [Continuou lendo](04-leitura-permitida-apos-remocao.png).
3. <a id="reconexao"></a>**12:10 · fora do grupo, em uma conexão nova.** [Foi recusado](05-reconexao-leitura-negada.png).
4. <a id="restauracao"></a>**12:16 · de volta ao grupo, em outra conexão.** [Voltou a ler](06-grupo-restaurado-leitura-permitida.png).

## O que isso muda em um desligamento?

**Tirar o grupo não basta. É preciso encerrar a conexão e testar a leitura.** Se eu tivesse conferido só o grupo, a leitura das 12:07 passaria despercebida.

## No CIAM-001 é igual?

**Não. Lá, o servidor confere o vínculo [a cada leitura](../../../../00-CIAM-001/04-engenharia-iam-ciam/autorizacao-por-empresa.md#vinculo),** e a retirada vale na leitura seguinte. São sistemas diferentes, e cada um precisa do próprio teste.

<a id="origem-e-limites"></a>

<details>
<summary><b>Para a equipe técnica: por que isso acontece?</b> Há uma explicação provável, e o token não foi inspecionado.</summary>

<br>

**A explicação compatível é que a conexão mantém a autorização carregada na entrada.** Como não inspecionei o token, ela continua como hipótese. Às 12:06:10, [Felipe já estava fora do grupo](03-felipe-ausente-do-grupo.png), com a conexão mantida.

**Origem das capturas e limites**

- Horários em UTC−03:00, exibidos junto aos comandos. O [estado inicial](01-grupo-e-compartilhamento-iniciais.png), às 11:51:53, mostra Felipe no grupo e a pasta RelatoriosFin.
- O [ticket](../../../operacao-itsm/fila-de-tickets.md#iam-009) inclui uma aprovação simulada às 11:50. Esse horário é fictício.
- Na prova das 12:10:22, `/delete` informa que a conexão não foi encontrada (2250). A lista vazia e a reconexão estão visíveis, e a desconexão anterior não está. A conexão SMB aceita ali não significa autorização para ler.
- O grupo foi restaurado às 12:12:19. A leitura das 12:16:59 veio depois de desconectar e reconectar.
- `Get-Date` registra o relógio perto do teste, e não o instante auditado de cada operação. A retirada é sustentada pelo estado posterior e pelo relato, sem evento de auditoria anexado.
- O operador informou que manteve a conexão às 12:07:07. O token, o protocolo e o inventário completo das sessões não foram coletados, então o resultado não vale para toda aplicação.
- Capturas sem edição. Senhas foram digitadas de forma oculta. O IP privado do laboratório foi mantido como contexto.

</details>

**Continue:** [quem ainda precisa de cada permissão?](../IAM-010/README.md) · [voltar ao portfólio](../../../../README.md#iam-corporativo)
