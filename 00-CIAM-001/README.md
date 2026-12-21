# CIAM-001 · Recuperação de acesso PJ após troca de aparelho

**Em andamento · Evidências até 20/12/2026**  
Um operador trocou de celular. Mesmo depois da aprovação da empresa, a leitura do relatório pode falhar. Para localizar a dificuldade, acompanho o pedido até a primeira leitura autorizada no novo aparelho.

[Experiência do operador](#problema-e-hipótese) · [Indicadores](#indicadores-da-jornada) · [Autenticação e autorização](#critérios-de-aceite-e-provas) · [Pendências](#próximos-testes-da-jornada-pj)

## Problema e hipótese

Na leitura guiada do protótipo local, “Continuar recuperação” sugeria que o operador já podia avançar enquanto aguardava o representante. A hipótese é que indicar quem deve agir e em qual canal ajude a pessoa a escolher o próximo passo. O teste com participante está pendente.

| Etapa | O que muda para o operador | Evidência |
|---|---|---|
| Aguardando a empresa | O representante com alçada precisa agir em um computador habilitado. A nova mensagem orienta o operador a consultar o andamento. | [Texto inicial e proposta para a tela de espera](provas/tela-de-espera.md) |
| Pedido aprovado | O operador pode iniciar a verificação de identidade. Se ela falhar, o novo celular permanece bloqueado. | [Verificação malsucedida no Flask](recuperacao-pj/rodada-02.txt#L87-L94) |
| Após a verificação | O operador tenta abrir o relatório. Só a leitura permitida confirma que ele recuperou o acesso. | [Comparação entre dois desfechos](provas/retomada.md) |

## Indicadores da jornada

**Análise planejada com dados sintéticos** · Cada tentativa da jornada será contada uma vez. Os 12 testes do Flask verificam regras e ficam fora do cálculo das taxas.

| Taxa | Numerador | Denominador |
|---|---|---|
| Conclusão do login | Tentativas com login concluído no prazo, mesmo que uma consulta posterior seja negada. | Logins iniciados com janela de observação completa. |
| Conclusão da recuperação | Tentativas com verificação e primeira leitura permitida no novo aparelho dentro do prazo. | Recuperações iniciadas com janela de observação completa. |

<details>
<summary>Como evitar dupla contagem e comparar os períodos</summary>

Preparar 20 a 30 tentativas sintéticas em CSV com `event_id`, `attempt_id`, horário UTC, jornada, aparelho no início, etapa, resultado e motivo. Registrar o início antes do login. Se houver vários desafios na mesma tentativa, usar `challenge_id`. Remover cópias idênticas pelo `event_id`, investigar IDs com conteúdo divergente e contar cada `attempt_id` uma vez na jornada.

Comparar dois períodos com a mesma janela, elegibilidade e definição de conclusão. Informar a data de corte, as contagens e a composição por aparelho novo ou conhecido. Se o denominador for zero, indicar taxa indisponível. Separar pendência de aprovação, aprovação sem retomada, falha, abandono registrado, janela aberta e ausência de desfecho. Medir MFA apenas com eventos de início e conclusão disponíveis.

</details>

**Aprovações sem retomada** · Contar os pedidos aprovados sem leitura registrada no prazo. Para cada tentativa, conferir o último evento e distinguir falha de verificação, recusa de leitura e possível lacuna na coleta. Uma resposta negativa após o login pode ser uma decisão correta de autorização.

## Critérios de aceite e provas

**[Login no navegador](login-clientes/README.md)** · O Keycloak autenticou o operador A e o Flask entregou o relatório da empresa A (L01). As provas de L02 e L03 são parciais. L04 aguarda execução com a mesma sessão iniciada pelo login.

[Diagrama OIDC](login-clientes/README.md#onde-o-acesso-é-decidido) · [Resultados no navegador](login-clientes/README.md#resultados-no-navegador) · [Reteste com sessão preparada](login-clientes/README.md#reteste-local)

**Regras no Flask local** · Os [12 cenários da matriz](recuperacao-pj/README.md#matriz-de-testes) passaram com sessões, aparelhos e verificação simulados. A recuperação completa com login integrado ainda não foi demonstrada.

| Regra | Resultado observado | Prova |
|---|---|---|
| Vínculo com a empresa do recurso | Após a retirada do vínculo, o operador manteve a sessão e perdeu a leitura. | [L02–L04 · Isolamento e retirada](provas/vinculo.md) |
| Alçada na confirmação | A perda de alçada impediu a aprovação e preservou a pendência. | [A01 e A02 · Aprovação](provas/alcada.md) |
| Estado do aparelho | O novo celular recebeu o relatório. O antigo perdeu a leitura na sessão já aberta. | [D01 · Revogação](provas/aparelhos.md) |
| Conclusão e uso único | O pedido foi consumido na primeira leitura autorizada. O servidor recusou o reúso. | [V01 e V02 · Retomada](provas/retomada.md) |
| Independência entre pedidos | A aprovação do primeiro pedido não liberou o segundo aparelho. | [V03 · Dois pedidos em Python](recuperacao-pj/README.md#por-que-comparar-dois-pedidos-em-python) |

[Regra de leitura](recuperacao-pj/primeiro_teste.py#L25-L47) · [Reprodução por cenário](recuperacao-pj/README.md#como-reproduzir) · [Saída da rodada](recuperacao-pj/rodada-02.txt)

## Referências públicas e escolhas do laboratório

O Itaú Empresas descreve [perfis com permissões distintas](https://www.itau.com.br/atendimento-itau/para-empresas/acessos/quais-sao-os-tipos-de-clientes-que-possuem-acesso-aos-canais-digitais), a [liberação do iToken do operador pelo representante legal em computador habilitado](https://www.itau.com.br/atendimento-itau/para-empresas/itoken/quais-sao-os-tipos-de-itoken-e-como-faco-o-cadastro) e a [necessidade de alçada para liberar o iToken](https://www.itau.com.br/atendimento-itau/para-empresas/itoken/consigo-gerenciar-todos-os-aplicativos-e-itokens-nos-computadores-habilitados).

O laboratório usa alçada simples e contas fictícias. A verificação simulada após aprovação, a revogação do aparelho antigo, o uso único do pedido e a primeira leitura como medida de conclusão são escolhas deste exercício. O projeto não reproduz a arquitetura interna do banco.

<a id="próximos-testes-da-jornada-pj"></a>
<a id="roteiro-das-provas"></a>

<details>
<summary><strong>Próximos testes e entregas pendentes</strong></summary>

- [ ] **Experiência** · Observar a primeira ação sem orientar o participante. Conferir estado, responsável, canal, legibilidade, contraste e próxima ação. Se a pessoa tentar avançar antes da aprovação, revisar a mensagem. Avaliar a sugestão de IA, registrar a decisão e retestar.
- [ ] **Recuperação** · Testar o início sem o aparelho antigo e os estados pendente e concluído. Conferir se o representante identifica o operador, a empresa, o aparelho, a operação e o efeito da aprovação. Expiração e cancelamento seguem fora da matriz executada.
- [ ] **Dados** · Conferir uma amostra à mão e comparar no Excel e no SQLite as tentativas, os denominadores e as taxas por período e aparelho.
- [ ] **Comunicação** · Apresentar o problema, o achado e o próximo teste em três slides. Explicar o critério de aceite, o controle de segurança e o resultado que faria rever a hipótese.
- [ ] **Engenharia** · Conferir o status `401` antes do login. Em L02, registrar o conteúdo do relatório B. Em L03, confirmar que A não recebeu esse conteúdo e conferir o motivo da recusa no log. Em [L04](login-clientes/README.md#próxima-verificação), retirar somente o vínculo de A e comparar sessão, relatório e motivo da decisão antes e depois. Restaurar o vínculo e retestar. Reproduzir e explicar uma decisão de acesso sem IA.

</details>

[Voltar ao portfólio](../README.md#recuperacao-pj)
