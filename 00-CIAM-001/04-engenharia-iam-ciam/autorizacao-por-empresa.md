# A pessoa pode ler os dados dessa empresa?

Regras de IAM/CIAM · **Autorização**

**Só enquanto tiver vínculo com ela, mesmo que a conta continue aberta.** Vínculo é a ligação do operador com a empresa. Quando ele acaba, o relatório para de abrir na leitura seguinte.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="quem-abre-qual-relatorio-celular.png">
    <img src="quem-abre-qual-relatorio.png" width="760" alt="Ter a conta aberta não basta. É preciso o vínculo. O relatório abre quando o operador A pede o da Empresa A, onde trabalha, e quando o operador B pede o da Empresa B, onde trabalha. O relatório não abre quando o operador A pede o da Empresa B, de outra empresa, nem quando ele pede o da Empresa A depois de perder o vínculo.">
  </picture>
</p>

<a id="a-pessoa-ainda-pode-ler-os-dados-dessa-empresa"></a>
<a id="a-mesma-pessoa-na-mesma-sessão-sem-o-vínculo"></a>
<a id="codigo"></a>
<a id="vinculo"></a>
<a id="l01-a-l03--trocar-o-número-do-relatório-não-abre-outra-empresa"></a>
<a id="l04--a-mesma-pessoa-na-mesma-sessão-sem-o-vínculo"></a>

## O que os testes mostraram?

**Os quatro casos da imagem responderam como previsto,** e nenhum dado de outra empresa apareceu. Veja o resultado de cada um:

- **Operador A:** [abriu o da Empresa A](testes-de-acesso/rodada-03.txt#L60-L64) e [foi recusado no da Empresa B](testes-de-acesso/rodada-03.txt#L72-L76).
- **Operador B:** [abriu o da Empresa B](testes-de-acesso/rodada-03.txt#L66-L70).
- **Operador A, sem o vínculo:** [abriu antes e foi recusado depois](testes-de-acesso/rodada-03.txt#L78-L85), sem sair da conta.

<a id="trocar-o-número-do-relatório-não-abre-outra-empresa"></a>

## E se a pessoa trocar o número do relatório?

**Não adianta.** O servidor descobre a empresa pelo próprio relatório, e não pelo que o celular informa. A falta dessa conferência é o [primeiro risco da lista da OWASP para APIs](https://api-security.owasp.org/editions/2023/en/0xa1-broken-object-level-authorization/), conhecido como **BOLA**.

**Para o cliente,** entrar de novo não resolve. Por isso, [a mensagem da tela](../01-produto-e-experiencia/mensagem-de-recusa.md) diz quem procurar.

<a id="o-que-o-servidor-confere-a-cada-leitura"></a>

<details>
<summary><b>Para a equipe técnica: como saber que a recusa veio do vínculo?</b></summary>

<br>

**Só o vínculo muda.** A conta, o celular, a permissão de leitura e o relatório ficam iguais. O teste confere o texto exato da resposta, o motivo interno, que passa de `leitura_permitida` para `vinculo_ausente_ou_inativo`, e se os cadastros continuaram como estavam. Uma recusa por causa do celular falharia nessa conferência.

**O código:** [a regra, linha por linha](regra-de-leitura.md) · [as três leituras](testes-de-acesso/primeiro_teste.py#L61-L89) · [o vínculo retirado](testes-de-acesso/primeiro_teste.py#L92-L118)

**Limite.** Este teste devolve o vínculo ao sair, sem fazer uma terceira leitura. No [teste com login pelo Keycloak](login-keycloak/README.md#vinculo-retirado), o vínculo foi devolvido, e o relatório abriu de novo.

</details>

**Continue:** [qual celular pode abrir o relatório?](troca-de-aparelho.md) · [voltar ao portfólio](../../README.md#engenharia-ciam)
