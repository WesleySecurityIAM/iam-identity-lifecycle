# Como medir se o acesso voltou?

Parte 3 · **Indicadores** · `Planejado` Excel e SQL

**Contando o relatório aberto, e não a aprovação.** Um pedido aprovado ainda pode parar no caminho. Quem conta só aprovações não enxerga esse cliente.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="dois-jeitos-de-contar-celular.png">
    <img src="dois-jeitos-de-contar.png" width="760" alt="Todos aprovados, e só um acesso recuperado. Contando as aprovações, são quatro de quatro. Contando o relatório aberto no prazo, é um de três: em um pedido o relatório abriu, em outro a confirmação falhou, e em outro não há registro depois da aprovação. O quarto ainda estava no prazo e ficou fora do cálculo.">
  </picture>
</p>

*Quatro pedidos fictícios, de 15 e 16/12/2026, do [arquivo de eventos](tentativas.csv).*

**Por que o relatório, e não um pagamento?** Porque consultar é o uso mais comum. Empresas clientes do Itaú fazem, em média, [27 acessos e três transações por mês](https://www.mobiletime.com.br/noticias/14/04/2025/itau-controle-app-pj/). No país, 80% das operações de empresas no celular não movem dinheiro ([Febraban, 2026, p. 25](https://cmsarquivos.febraban.org.br/Arquivos/documentos/PDF/Pesquisa%20Febraban%202026.pdf)).

<a id="calculo"></a>

## Quantos recuperaram o acesso no prazo?

**Um de três.** Cada pedido tem 15 minutos, contados do início. Em horário UTC:

- **REC-A não recuperou.** De 23h46 a 00h01. A confirmação de identidade falhou.
- **REC-B recuperou.** De 23h59 a 00h14. O relatório abriu às 00h03.
- **REC-C não recuperou.** De 00h02 a 00h17. Não há registro depois da aprovação.
- **REC-D ficou fora do cálculo.** De 00h13 a 00h28. A análise parou às 00h20, com o prazo ainda aberto.

<a id="regras-para-a-conta-ser-confiável"></a>

<details>
<summary><b>Que regras deixam o cálculo confiável?</b></summary>

<br>

1. **O que conta em cada taxa.** No login, quem entrou no prazo, mesmo que a leitura seja recusada depois. Na recuperação, a primeira leitura permitida no celular do pedido, depois da aprovação e da verificação. Ela não mostra que a pessoa já pode pagar.
2. **Mesmo prazo para todos.** São 15 minutos, contados do início. É uma escolha do laboratório, e não uma regra de banco. O dia de início, em UTC, define o período. O REC-B começou em um dia e terminou no outro, então vale o primeiro.
3. **Sem duplicados.** Cada evento tem um número, o `event_id`, e conta uma vez. Aqui, a leitura do REC-B aparece duas vezes: são 12 linhas e 11 eventos. Se dois conteúdos diferentes tiverem o mesmo número, investigo antes de fechar o cálculo.
4. **Uma vez por tentativa.** Cada tentativa, identificada pelo `attempt_id`, conta uma vez. Quem ainda está no prazo fica separado. Sem tentativas para dividir, a taxa aparece como indisponível.
5. **Aprovação não é requisito.** Um pedido que ainda espera a empresa também entra no cálculo, quando o prazo acaba.
6. **Períodos comparáveis.** Os dois têm a mesma duração e a mesma regra. Mostro a fração, a taxa e a diferença em pontos percentuais. Antes de interpretar, confiro se mudou a proporção de aparelhos novos e conhecidos.

</details>

<details>
<summary><b>Por que o login tem uma taxa separada?</b></summary>

<br>

Porque entrar e não conseguir ler pode ser a proteção funcionando, e não uma falha de login.

- **Taxa de login:** quem entrou na conta. Ainda não tem dados.
- **Taxa de recuperação:** quem abriu o relatório no celular novo, dentro do prazo.

</details>

**Limite.** Quatro pedidos conferem a regra do cálculo, mas não mostram se uma mudança na tela ajudou.

<a id="proximas-entregas"></a>
<a id="próximas-entregas"></a>

## O que falta entregar?

<a id="excel"></a>

### Excel · Onde investigar uma mudança na recuperação?

`Planejado` **É o que a comparação de dois períodos vai mostrar,** por tipo de aparelho. Se a diferença estiver nos celulares novos, separo os pedidos pela última etapa.

<a id="sql"></a>

### SQL · Os mesmos pedidos explicam a taxa nas duas ferramentas?

`Planejado` **É o que o mesmo cálculo no SQLite vai mostrar,** pedido por pedido. Totais iguais podem esconder pedidos diferentes.

<a id="relatos--em-que-etapa-os-clientes-pj-dizem-que-pararam"></a>
<a id="powerpoint--que-decisão-os-dados-ajudam-a-defender"></a>
<a id="relatos"></a>

**Continue:** [o que a pessoa faz primeiro, sem ajuda?](../01-produto-e-experiencia/teste-com-pessoas.md) · [voltar ao portfólio](../../README.md#3-acompanhar-indicadores-e-desempenho)
