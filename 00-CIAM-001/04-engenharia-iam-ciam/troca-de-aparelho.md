# Qual celular pode abrir o relatório?

Regras de IAM/CIAM · **Gestão de dispositivos**

**Só o que está autorizado naquele momento.** Na troca, a autorização sai do celular antigo e vai para o novo.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="depois-da-troca-celular.png">
    <img src="depois-da-troca.png" width="760" alt="A mesma conta, em dois celulares, depois da troca. No celular novo, o relatório abre. No celular antigo, o relatório não abre mais, mesmo com a conta ainda aberta.">
  </picture>
</p>

<a id="codigo"></a>
<a id="d01--mesmo-operador-em-duas-sessões"></a>
<a id="o-mesmo-operador-em-duas-sessões"></a>

## O que o teste mostrou?

**Só a autorização mudou, e foi ela que decidiu.** O mesmo operador usou os dois celulares:

- **Celular novo:** recusado antes da troca e aberto depois.
- **Celular antigo:** aberto antes da troca e recusado depois.

**A prova:** [o que o servidor respondeu nas quatro leituras](testes-de-acesso/rodada-03.txt#L49-L58)

## Por que testar os dois?

**Porque o antigo pode ficar esquecido.** Se a equipe olhar só o celular novo, a troca parece pronta enquanto o antigo ainda mostra os dados da empresa.

## E se o aparelho for um computador?

**A pergunta do servidor é a mesma.** A regra não olha o tipo do aparelho. Aqui, testei só celulares.

<a id="regra-do-celular"></a>

<details>
<summary><b>Para a equipe técnica: como saber que a recusa veio do celular?</b> O registro guarda o motivo.</summary>

<br>

**O motivo interno foi `aparelho_sem_autorizacao` nas duas recusas.** O servidor consulta o estado pela combinação de operador, empresa e celular. O cookie do celular antigo não mudou, então a conta continuou aberta. Sem sessão, a resposta seria `401`, e não `403`.

**O código:** [a regra, linha por linha](regra-de-leitura.md#3-este-celular-está-autorizado) · [o teste das quatro leituras](testes-de-acesso/primeiro_teste.py#L128-L166)

**Limite.** Este teste muda o cadastro diretamente. [Outros dois](recuperacao-e-uso-unico.md#verificacao) mostram quando a troca pode acontecer. Os celulares são identificadores simulados. O teste não demonstra posse física, vínculo criptográfico com o dispositivo nem encerramento da sessão no provedor.

</details>

**Continue:** [quem pode aprovar o pedido?](alcada-na-confirmacao.md) · [voltar ao portfólio](../../README.md#engenharia-ciam)
