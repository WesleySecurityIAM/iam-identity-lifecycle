# Recuperação PJ · O representante aprovou. O acesso voltou?

**A aprovação permite iniciar a verificação de identidade.** Quando a verificação falhou em [V01](rodada-02.txt#L87-L94), o novo celular continuou bloqueado. Em [V02](rodada-02.txt#L96-L106), o operador abriu o relatório no celular novo, o antigo perdeu a leitura e a nova tentativa de usar o pedido foi recusada.

**12 de 12 cenários passaram no Flask local.** A [rodada de 15/12](rodada-01.txt) e o [reteste de 20/12/2026](rodada-02.txt) produziram os mesmos resultados. O cliente de testes começa com a identidade na sessão. Dados, aparelhos e verificações são simulados, sem login em um provedor externo.

[Matriz de testes](#matriz-de-testes) · [Regra de leitura](#onde-o-flask-decide) · [Decisão de Produto](#decisão-de-produto) · [Como reproduzir](#como-reproduzir)

## Decisão de Produto

Na leitura guiada do protótipo, o botão “Continuar recuperação” deu a impressão de que o operador já podia avançar enquanto aguardava a empresa. A expressão “canal da empresa” também deixou dúvida sobre onde aprovar. Separei as orientações por estado.

| Estado do pedido | Quem age agora | Ação proposta no celular novo |
|---|---|---|
| Aguardando liberação | Um representante com poder de aprovação na empresa abre o pedido no portal, em computador habilitado. | **Consultar andamento** |
| Aprovado, aguardando verificação | O operador conclui a verificação no novo aparelho. | **Continuar recuperação** |
| Verificado, aguardando retomada | O operador tenta abrir o relatório da empresa. | **Abrir relatório**. O servidor confere novamente os direitos. |

**Próximo teste de compreensão.** Mostrar a tela sem instruções, observar a primeira ação e pedir à pessoa que explique quem deve agir e como voltar. Se a pessoa ainda tentar avançar antes da aprovação, revisar a mensagem. Se entender a tela e continuar bloqueada, investigar a próxima etapa antes de mudar o texto. Esse teste com participante está pendente.

**Critério de aceite.** Enquanto o pedido estiver pendente, oferecer consulta de andamento. Após a aprovação, permitir iniciar a verificação e manter o celular novo sem acesso ao relatório. A interface é um protótipo. A matriz abaixo verifica o comportamento do servidor.

## Onde o Flask decide

```mermaid
flowchart TD
    A["Operador pede o relatório"] --> B["Flask identifica o operador pela sessão simulada"]
    B --> C["Servidor consulta a empresa dona do relatório"]
    C --> D{"Pode ler e ainda tem vínculo ativo com essa empresa?"}
    D -->|Não| F["403 · Leitura negada, sem o relatório"]
    D -->|Sim| E{"Aparelho autorizado para esse operador e empresa?"}
    E -->|Não| F
    E -->|Sim| G["200 · Entrega o relatório"]
```

O Flask consulta o vínculo **a cada leitura**. Isso permite aplicar uma retirada de acesso já na próxima requisição, mesmo com a sessão aberta. Se o cadastro fosse externo, a decisão também dependeria do tempo de resposta e da disponibilidade dessa fonte.

## Matriz de testes

**12/12 passaram no Flask local com sessões simuladas.** Clique no ID para abrir o trecho do reteste de 20/12/2026. Cada cenário conta uma vez, mesmo quando contém várias requisições. O executor para na primeira divergência.

### Leitura e aparelhos

[Regra e testes de leitura](primeiro_teste.py) · Os dois operadores têm o papel de leitor. Cada um começa vinculado à própria empresa. As negativas retornam apenas `Leitura negada.`. Nos cenários abaixo, o teste confere o motivo interno e verifica se a consulta preservou os cadastros.

| ID | Ação e condição | Esperado | Observado |
|---|---|---|---|
| [L01](rodada-02.txt#L3-L7) | A lê o relatório A | Permitir | `200` com o relatório A |
| [L02](rodada-02.txt#L9-L13) | B lê o relatório B | Permitir | `200` com o relatório B |
| [L03](rodada-02.txt#L15-L19) | A pede o mesmo relatório B de L02 | Negar por falta de vínculo com B | `403` sem relatório |
| [L04](rodada-02.txt#L21-L28) | Inativar só o vínculo de A e repetir A → A na mesma sessão | Negar na próxima leitura | `200 → 403`. Operador, aparelho e recurso mantidos |
| [D01](rodada-02.txt#L30-L39) | Alterar os estados dos dois aparelhos de A e repetir a leitura | Permitir apenas no autorizado | Novo `403 → 200`. Antigo `200 → 403`, com o mesmo cookie antes e depois |

### Aprovação pelo representante

[Abertura e confirmação](teste_aprovacao.py) · O representante atua em sessão própria. A alçada é o poder de aprovar aquela operação pela empresa do pedido. O servidor verifica vínculo e alçada tanto na abertura (`GET`) quanto na confirmação (`POST`). Nos quatro cenários, o novo aparelho permaneceu pendente e o antigo autorizado.

| ID | Condição na REC-001 | Esperado | Observado |
|---|---|---|---|
| [A01](rodada-02.txt#L41-L49) | Representante habilitado da empresa A | Liberar a verificação | `200` na confirmação. Pedido aguarda verificação |
| [A02](rodada-02.txt#L51-L60) | Perdeu só a alçada após abrir o pedido | Recusar a confirmação | Abertura `200`, confirmação `403`. Pedido pendente |
| [A03](rodada-02.txt#L62-L69) | Representante de B tenta aprovar por A | Ocultar o pedido e negar a ação | `403` nas duas operações. Pedido pendente |
| [A04](rodada-02.txt#L71-L85) | Após a recusa, outro representante habilitado assume o mesmo pedido | Registrar quem aprovou | Primeiro `403`, segundo `200`. Aprovador registrado como `representante-a2` |

### Verificação, retomada e uso único

[Verificação e conclusão](teste_verificacao.py) · [Aprovação por pedido](teste_aprovacao_por_pedido.py). O teste prepara no servidor o resultado da verificação para o pedido, operador e aparelho. A mudança de aparelho ocorre após verificação favorável. O pedido passa a `aguardando_retomada` e só fica `consumido` quando a sessão correspondente recebe o relatório esperado.

| ID | Condição | Esperado | Observado |
|---|---|---|---|
| [V01](rodada-02.txt#L87-L94) | Pedido aprovado, verificação falha | Preservar os aparelhos e aguardar verificação | Verificação `403`. Novo `403`, antigo `200` |
| [V02](rodada-02.txt#L96-L106) | Verificar, ler no novo e tentar usar a REC-001 outra vez | Trocar os estados e concluir uma vez | Novo `200`, antigo `403`. Repetição `409` sem alterar aparelhos nem horário de conclusão |
| [V03](rodada-02.txt#L108-L113) | Mesmo operador e empresa, pedidos para aparelhos distintos | Exigir aprovação própria da REC-002 | Bloqueado até a própria aprovação. [Comparação em Python](#por-que-comparar-dois-pedidos-em-python) |

### Por que comparar dois pedidos em Python?

**Etapa V03 · entre a aprovação e a verificação.** Depois de testar o uso único em V02, restava outra pergunta. Se o operador já tem um pedido aprovado, o que impede a liberação de um segundo celular sem uma nova decisão da empresa?

**Para Produto.** O representante autoriza a recuperação daquele aparelho. Por isso, a REC-002 deve mostrar “Aguardando liberação” enquanto só a REC-001 tiver sido aprovada. Em uma investigação, procurar a aprovação pelo número do pedido evita orientar o operador a repetir o login quando falta a decisão do representante.

**Para Engenharia.** O [script em Python](teste_aprovacao_por_pedido.py) cria dois pedidos do mesmo operador na mesma empresa, cada um para um aparelho. Aprova a REC-001 como controle. Depois compara **a REC-002 consigo mesma**, mantendo a sessão, o aparelho e o resultado favorável da verificação simulada.

| O que muda na REC-002 | POST de verificação | GET do relatório | Efeito observado |
|---|---|---|---|
| Só a REC-001 foi aprovada | `409` | `403` | REC-002 pendente, sem relatório. Pedidos e aparelhos preservados |
| Representante aprova também a REC-002 | `200` | `200` | REC-002 consumida após a leitura. REC-001 continua aprovada e seu aparelho continua pendente |

O script compara o corpo das respostas e o estado dos cadastros. Assim, detecta inclusive uma recusa que devolvesse o código esperado e alterasse o pedido indevidamente. [Ver a saída de V03](rodada-02.txt#L108-L113)

**Por que dois conflitos?** Em V02 o pedido já foi consumido. Em V03 ainda está pendente. O `409` indica que a etapa solicitada é incompatível com o estado do pedido.

## Como reproduzir

Usei Python 3.12.16 e Flask 3.1.3. Baixe o repositório e abra o terminal em `00-CIAM-001/recuperacao-pj`. O [executor](reproduzir.py) usa o cliente de testes do Flask em processos isolados. Dispensa navegador, servidor em execução, conta e credenciais.

**Windows · PowerShell**

```powershell
py -3.12 -m venv .venv
& '.\.venv\Scripts\python.exe' -m pip install Flask==3.1.3
& '.\.venv\Scripts\python.exe' reproduzir.py
```

**Linux ou macOS**

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install Flask==3.1.3
.venv/bin/python reproduzir.py
```

A última linha esperada é `12/12 cenarios passaram.` Para repetir só a perda de alçada, a conclusão e a separação dos pedidos, acrescente `A02 V02 V03` depois de `reproduzir.py`. Compare cada ID com o [reteste de 20/12](rodada-02.txt).

**Alcance da prova.** Os pedidos começam em memória. A troca planejada foi testada em sequência, sem concorrência ou persistência transacional. A simulação não comprova identidade real, posse criptográfica do aparelho, revogação emergencial, expiração ou cancelamento.

[Voltar à jornada PJ e aos indicadores](../README.md) · [Portfólio](../../README.md#recuperacao-pj)
