# As contas de emergência funcionam quando o acesso normal falha?

**Elas administram o ambiente, mas a falha real não foi testada.** Duas contas alternativas entraram no portal do Entra e administraram o mesmo grupo de teste. Uma criou o grupo, e a outra alterou e excluiu.

**O que falta para confiar nelas numa emergência.** Os dois métodos de MFA usados podem depender do mesmo celular, e o uso das passkeys cadastradas não foi comprovado. Ainda falta provar que elas funcionam sem o aparelho habitual.

PROC-BG-001 · teste de **24/09/2026** · [procedimento e pendências](../../../operacao-itsm/PROC-BG-001-acesso-emergencia.md)

## Sequência essencial — pelo horário do evento

Horários de Brasília (UTC−03:00). Siga de cima para baixo; os números dos arquivos preservam seus identificadores, não a ordem de execução. A consulta de uma tela pode ser posterior ao evento que ela documenta.

| Ordem / horário | Por que e o que ocorreu |
|---|---|
| 1 — 17:24:17 / 17:25:52 | Criar duas identidades alternativas.<br>**Prova necessária:** [Criação auditada](11-eventos-do-teste.md#criacao) e [01 — contas Member/cloud-only](12-recortes-das-capturas.md#contas). |
| 2 — 18:55:22 | Verificar o método usado pela bg-lab-01.<br>**Prova necessária:** [07–08 — identidade, senha e notificação da mesma tentativa](12-recortes-das-capturas.md#mfa). |
| 3 — 19:03:43 / 19:04:04 | Atribuir Global Administrator às contas alternativas.<br>**Prova necessária:** [Atribuições auditadas](11-eventos-do-teste.md#papeis) e [02 — atribuições diretas](12-recortes-das-capturas.md#contas). |
| 4 — 19:07:05 | Confirmar entrada da bg-lab-01 no Azure Portal.<br>**Prova necessária:** [Entrada com código 0](11-eventos-do-teste.md#entradas), MFA previamente satisfeita. |
| 5 — 19:12:10 | Testar uma operação administrativa pela bg-lab-01.<br>**Prova necessária:** [03 — grupo criado, sem membros](12-recortes-das-capturas.md#operacoes) e [evento Add group](11-eventos-do-teste.md#grupo). |
| 6 — 19:21:25 | Confirmar entrada da bg-lab-02 no Azure Portal.<br>**Prova necessária:** [Entrada com código 0](11-eventos-do-teste.md#entradas), MFA previamente satisfeita. |
| 7 — 19:23:09 | Identificar o método usado pela bg-lab-02.<br>**Prova necessária:** [09–10 — identidade, senha e código OATH da mesma tentativa](12-recortes-das-capturas.md#mfa). |
| 8 — 19:24:38 | Testar alteração pela outra conta no mesmo objeto.<br>**Prova necessária:** [04 — descrição alterada](12-recortes-das-capturas.md#operacoes) e [evento Update group](11-eventos-do-teste.md#grupo). |
| 9 — 19:26:14 | Limpar o recurso temporário.<br>**Prova necessária:** [Delete group pela bg-lab-02](11-eventos-do-teste.md#grupo). |

O grupo validado aparece como `GRUPO-EMERG-01`. O ensaio do administrador habitual usou outro objeto, `GRUPO-ENSAIO-01`. `ADMIN-LAB-001` aparece nas provas 01–02 como executor da preparação.

<a id="preparacao"></a>
<a id="operacao"></a>
<a id="autenticacao"></a>

## Correlação e limites da autenticação

Cada par 07–08 e 09–10 liga identidade à etapa de autenticação. As etapas têm `Succeeded=Yes` e MFA concluída. O status geral `Interrupted` corresponde à pergunta sobre permanecer conectado. Os eventos de entrada com código 0 estão separados na sequência.

As tentativas dos pares 07–08 e 09–10 são identificadas pelos aliases MFA-BG-01 e MFA-BG-02 no recorte público. Security Defaults aparece aplicado. As telas foram coletadas às 20:25–20:26. O roteiro usa os horários dos eventos.

<a id="limpeza-e-limites"></a>

## Fechamento e limites

Grupo temporário excluído; atribuições administrativas mantidas na captura 02. Notificação e código OATH podem depender do mesmo celular; OATH não identifica sozinho aplicativo/dispositivo. Passkeys foram cadastradas, mas seu uso não foi comprovado. Custódia independente, recuperação sem dispositivo habitual e alertas automáticos permanecem a validar. O ensaio demonstra administração alternativa, sem alegar recuperação após indisponibilidade real.

<details>
<summary>Registros adicionais e preservação — fora do roteiro essencial</summary>

[05 — Extrato de auditoria](05-audit-extrato.json) inclui cadastro de passkeys às 18:53:29 e 19:20:49 e ensaio do administrador habitual às 19:08:55–19:11:09 em GRUPO-ENSAIO-01. [06 — Extrato de entradas](06-signins-extrato.json) inclui a entrada habitual às 18:46:40 e um desafio anterior da bg-lab-01 por notificação às 18:42:53.

As oito capturas originais, os JSONs completos e os manifestos ficam na área privada. Os recortes públicos usam transcrições e aliases. Os extratos derivam de 171 eventos de auditoria e 93 entradas interativas e preservam os horários, resultados e hashes das fontes.

</details>

**Continue:** [O convidado perde o acesso no encerramento?](../REQ-GUEST-001/README.md) · [mapa de evidências](../../../README.md#casos-complementares) · [voltar ao portfólio](../../../../README.md#iam-corporativo)
