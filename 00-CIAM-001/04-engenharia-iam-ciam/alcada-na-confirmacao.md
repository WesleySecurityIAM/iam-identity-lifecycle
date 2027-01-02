# Quem pode aprovar o pedido?

Regras de IAM/CIAM · **Autorização**

**Só quem tem esse poder na hora de confirmar.** Ele se chama **alçada**, e o servidor confere duas vezes: ao abrir o pedido e ao confirmar.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="alcada-retirada-celular.png">
    <img src="alcada-retirada.png" width="760" alt="O poder de aprovar acabou antes do clique. Ao abrir o pedido, o representante ainda podia aprovar. Ao confirmar, a empresa já tinha retirado esse poder, e o servidor recusou. O pedido continua pendente, à espera de outro representante.">
  </picture>
</p>

<a id="codigo"></a>
<a id="a01-e-a02--a-permissão-mudou-entre-abrir-e-confirmar"></a>
<a id="a-permissão-mudou-entre-abrir-e-confirmar"></a>
<a id="outra-empresa-e-troca-de-representante"></a>

## O que os testes mostraram?

**Sem alçada na empresa do pedido, ninguém aprovou.**

1. **Representante com alçada.** Viu quem pedia, de qual celular e o que a aprovação faria. Depois, aprovou, e o pedido passou a esperar o operador.
2. **Representante que perde a alçada antes de confirmar.** Foi recusado, e o pedido continuou pendente.
3. **Representante de outra empresa.** Foi recusado ao abrir e ao confirmar, sem ver os dados do pedido.
4. **Outro representante assume o pedido.** O primeiro foi recusado, e o segundo aprovou. O pedido guarda quem aprovou.

**A prova:** [o que o servidor respondeu nos quatro testes](testes-de-acesso/rodada-03.txt#L3-L47)

## O que isso muda para o cliente?

**Ele continua esperando alguém que possa aprovar.** Abrir o pedido não garante a aprovação. Por isso, a tela não pode mostrar que deu certo antes da hora.

<details>
<summary><b>Para a equipe técnica: por que conferir duas vezes?</b> Porque a permissão pode mudar entre abrir e confirmar.</summary>

<br>

Essa brecha tem nome em segurança: **TOCTOU**, do inglês *time of check to time of use*. A [OWASP, na seção 2.8](https://cheatsheetseries.owasp.org/cheatsheets/Transaction_Authorization_Cheat_Sheet.html#28-system-should-check-each-transaction-execution-and-make-sure-it-has-been-properly-authorized), pede uma conferência final no momento da execução.

Ao confirmar, o servidor pega a empresa do pedido e confere de novo o vínculo e a alçada. Com a alçada retirada, o motivo interno foi `sem_alcada_vigente`. Com outra empresa, foi `sem_vinculo_na_empresa`. Em nenhum dos testes a aprovação mudou a autorização dos celulares.

**O código:** [a regra](testes-de-acesso/teste_aprovacao.py#L19-L51) · [os quatro testes](testes-de-acesso/teste_aprovacao.py#L59-L135)

**Limite.** Alçada simples, em memória. O último teste troca o representante, sem exigir duas assinaturas.

</details>

**Continue:** [quando o pedido pode ser encerrado?](recuperacao-e-uso-unico.md) · [voltar ao portfólio](../../README.md#engenharia-ciam)
