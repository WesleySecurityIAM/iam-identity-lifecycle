# Quem age em cada etapa da recuperação?

Parte 1 · **Produto**

**O operador pede, a empresa aprova, e o operador termina.** São duas pessoas, em dois aparelhos. Por isso, a tela precisa dizer de quem é a vez.

<a id="aprovacao"></a>
<a id="do-pedido-à-primeira-leitura"></a>
<a id="o-que-cada-pessoa-faz"></a>

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="quem-age-celular.png">
    <img src="quem-age.png" width="760" alt="De quem é a vez em cada etapa? Um, pedido: o operador pede o acesso no celular novo. Dois, aprovação: o representante aprova o pedido no computador. Três, verificação: o operador confirma quem é, no celular novo. Nas três primeiras etapas, o relatório continua bloqueado, mesmo depois da aprovação. Quatro, acesso: o operador abre o relatório no celular novo.">
  </picture>
</p>

## O que precisa valer em cada etapa?

**Cada etapa tem uma condição, e só a última devolve o acesso.**

1. **Pedido:** dá para pedir sem o celular antigo.
2. **Aprovação:** o representante precisa ter esse poder, chamado de **alçada**.
3. **Verificação:** se a confirmação falhar, o celular continua bloqueado.
4. **Acesso:** o servidor confere a permissão antes de abrir o relatório.

<a id="o-que-esse-mapa-ajuda-a-decidir"></a>

## Por que não liberar o celular novo na hora?

**Porque a senha pode estar com outra pessoa.** Se ela bastasse, quem a descobrisse abriria o relatório em qualquer celular. O preço dessa proteção é a espera, e a tela precisa explicá-la.

<a id="referencias"></a>
<a id="de-onde-veio-o-caso-e-o-que-é-escolha-minha"></a>

## O caso é simulado. De onde vem cada parte?

**Das páginas que os bancos publicam para empresas, com o Itaú Empresas como base:**

- **Quem libera é o representante,** em um [computador já habilitado](https://www.itau.com.br/atendimento-itau/para-empresas/itoken/quais-sao-os-tipos-de-itoken-e-como-faco-o-cadastro). O operador que [bloqueia a senha](https://www.itau.com.br/atendimento-itau/para-empresas/acessos/como-faco-o-desbloqueio-da-senha-eletronica) também depende de alguém da empresa.
- **Ele precisa ter esse poder,** com a [alçada marcada no perfil](https://www.itau.com.br/atendimento-itau/para-empresas/itoken/consigo-gerenciar-todos-os-aplicativos-e-itokens-nos-computadores-habilitados).
- **Se a confirmação falha, a vez pode ser do banco.** Na conta pessoal, ele pode [entrar em contato em até 24 horas](https://www.itau.com.br/atendimento-itau/para-voce/itoken/como-habilitar-o-itoken-no-meu-aplicativo-itau).
- **O celular antigo para de valer.** No Itaú Emps, instalar o iToken no celular novo [desativa o antigo](https://www.itau.com.br/emps/perguntas).
- **A tela precisa dizer o que falta.** No Open Finance, o [Banco Central](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Instru%C3%A7%C3%A3o%20Normativa%20BCB&numero=760) manda informar com clareza as etapas que faltam.

<details>
<summary><b>O que é escolha minha?</b></summary>

<br>

- **O prazo de 15 minutos** para contar um pedido como recuperado. Não encontrei esse número em nenhuma página de banco.
- **O registro perdido,** na parte de investigação. O cliente não vê essa falha, então nenhuma reclamação a mostraria.
- **Bloquear até a consulta.** No Itaú Empresas, o [acesso básico](https://www.itau.com.br/atendimento-itau/para-empresas/acessos/quais-as-diferencas-do-acesso-basico-e-completo-no-login-itau) permite consultar só com a senha. Aqui, o relatório também exige o celular liberado, para testar juntos o aparelho e a permissão. O BTG segue uma [regra parecida](https://empresas.btgpactual.com/seguranca).
- **Confirmar quem é depois da aprovação.** O Santander publica [essa mesma ordem](https://www.santander.com.br/blog/seus-negocios/id-santander-para-empresas/). A página do Itaú Empresas não mostra esse passo para o operador.
- **Uma aprovação só.** É também o padrão inicial no Itaú Empresas, e a empresa pode [exigir duas](https://www.itau.com.br/atendimento-itau/para-empresas/pagamentos/o-que-e-alcada-dupla).

No protótipo, a aprovação e a verificação são simuladas.

</details>

<details>
<summary><b>Como cada banco libera o celular novo da empresa?</b></summary>

<br>

**Depende do banco.** No Itaú Empresas, no [Santander](https://www.santander.com.br/blog/seus-negocios/id-santander-para-empresas/) e no [Banco do Brasil](https://www.bb.com.br/site/pro-seu-negocio/seguranca/liberacao-de-dispositivos/), alguém da empresa pode liberar. No [Bradesco](https://seguranca.bradesco/seguranca-informacao/dispositivos-de-seguranca) e no [BTG](https://empresas.btgpactual.com/duvidas-frequentes), a própria pessoa ativa o celular com senha e rosto. Este caso estuda o primeiro caminho, em que o operador pode ficar parado à espera de outra pessoa.

As páginas dos bancos são públicas. As do Itaú e a do Santander foram consultadas em 01/01/2027, e as outras, em 22/12/2026.

</details>

**Continue:** [o que a tela diz em cada momento?](prototipo/README.md) · [voltar ao portfólio](../../README.md#produto-e-indicadores)
