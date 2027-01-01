// Executar com Node.js e Playwright instalado. O protótipo em si depende só do navegador.
const assert = require('node:assert/strict');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require('playwright');

const tamanhos = [[320, 640], [390, 844], [820, 1000], [1366, 768], [1440, 900]];
const inicio = 'Recupere seu acesso';
const esperas = { old: 'Pedido em análise', new: 'Aguardando liberação' };
const botoes = { old: 'Continuar recuperação', new: 'Consultar andamento' };
const finais = { ok: 'Acesso recuperado', fail: 'Verificação sem sucesso', denied: 'Acesso indisponível' };
// Só a leitura permitida completa as quatro etapas. Falha e recusa marcam onde o pedido parou.
const barras = { ok: 'on,on,on,on', fail: 'on,on,warn,', denied: 'on,on,on,stop' };
const etapas = ['Pedido', 'Aprovação', 'Verificação', 'Acesso'];
const etapaFinal = { ok: 4, fail: 3, denied: 4 };

async function testar(page, versao, cenario) {
  const agir = () => page.click('#action');
  const titulo = () => page.textContent('#title');
  const simbolo = () => page.getAttribute('#symbol', 'href');
  const barra = () => page.$$eval('.steps span', lista => lista.map(e => e.className).join(','));
  // O número e o nome da etapa, como o leitor de tela lê.
  const conferirEtapa = async n => assert.equal(await page.textContent('#step'), `Etapa ${n} de 4: ${etapas[n - 1]}`);
  const marcados = () => page.$$eval('[aria-pressed=true]',
    lista => lista.map(b => b.dataset.scenario || b.dataset.variant).join(','));
  const cabeNaTela = () => page.evaluate(() => document.documentElement.scrollWidth <= innerWidth);

  // No painel, cada escolha mostra a tela na hora, sem nenhum toque no celular.
  await page.click('#reset');
  assert.equal(await titulo(), inicio);
  await conferirEtapa(1);
  await page.click('[data-variant=' + versao + ']');
  assert.equal(await titulo(), esperas[versao]);
  await conferirEtapa(2);
  await page.click('[data-scenario=' + cenario + ']');
  assert.equal(await titulo(), finais[cenario]);
  await conferirEtapa(etapaFinal[cenario]);
  assert.equal(await simbolo() === '#check', cenario === 'ok');
  assert.equal(await barra(), barras[cenario]);
  // As linhas do relatório só aparecem quando a leitura foi permitida.
  assert.equal(await page.isVisible('#lines'), cenario === 'ok');
  assert.equal(await marcados(), cenario + ',' + versao);
  assert(await cabeNaTela());

  // O mesmo pedido, agora desde o começo e pelos botões do celular.
  await page.click('#replay');
  assert.equal(await titulo(), inicio);
  assert(await cabeNaTela());
  await agir();
  await page.click('#mode');
  assert.equal(await page.isVisible('aside'), false);
  assert.equal(await titulo(), esperas[versao]);
  assert.equal(await page.textContent('#action span'), botoes[versao]);
  assert(await cabeNaTela());
  await agir();
  assert.equal(await titulo(), esperas[versao]);
  // A consulta mostra a hora, para não ficar desatualizada quando a aprovação chega depois.
  assert.match(await page.textContent('#feedback'), /^Atualizado às \d{2}h\d{2}: aguardando liberação\.$/);
  await page.click('#help');
  assert(await page.isVisible('#helpText'));
  await page.click('#help');
  if (versao === 'old') {
    await page.keyboard.press('Alt+a');
  } else {
    await page.click('#back');
    await page.click('#approve');
    await page.click('#mode');
  }
  await agir();
  // A aprovação devolve a ação ao operador, sem o símbolo reservado ao acesso recuperado.
  assert.equal(await titulo(), 'Falta um passo: confirme sua identidade');
  assert.notEqual(await simbolo(), '#check');
  assert.equal(await barra(), 'on,on,on,');
  await conferirEtapa(3);
  await agir();
  assert.equal(await titulo(), 'Verifique sua identidade');
  await conferirEtapa(3);
  await agir();
  if (cenario !== 'fail') {
    assert.equal(await titulo(), 'Identidade verificada');
    // A última etapa ainda está aberta: falta abrir o relatório.
    assert.equal(await barra(), 'on,on,on,now');
    await conferirEtapa(4);
    await agir();
  }
  assert.equal(await titulo(), finais[cenario]);
  assert.equal(await simbolo() === '#check', cenario === 'ok');
  assert.equal(await barra(), barras[cenario]);
  assert(await cabeNaTela());
  await agir();
  if (cenario === 'fail') {
    await agir();
    assert.equal(await titulo(), finais.fail);
  } else if (cenario === 'denied') {
    // A recusa diz quem procurar, na mesma ordem: primeiro a empresa, depois o atendimento.
    assert.match(await page.textContent('#detail'), /responsável pelos acessos da Empresa A .*REC-001/);
    assert.match(await page.textContent('#feedback'), /procure o atendimento .*REC-001/);
    assert.equal(await page.isVisible('#summary'), false);
  } else {
    assert.equal(await page.isVisible('#lines'), true);
    assert.equal(await page.locator('#summary li:visible').count(), 3);
  }
  await page.click('#back');
  assert(await page.isVisible('aside'));
}

// Em cada tela, mede o contraste das letras e o da linha que mostra onde o teclado está.
// A WCAG 2.1, no nível AA, pede pelo menos 4,5 nas letras e 3 nessa linha.
async function conferirContraste(page) {
  const medir = quem => page.evaluate(quem => {
    const cor = texto => texto.match(/[\d.]+/g).map(Number);
    const luz = rgb => rgb.slice(0, 3).map(v => v / 255).map(v => v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4)
      .reduce((soma, v, i) => soma + v * [0.2126, 0.7152, 0.0722][i], 0);
    const fundo = e => {
      for (; e; e = e.parentElement) {
        const c = cor(getComputedStyle(e).backgroundColor);
        if (c.length === 3 || c[3] === 1) return c;
      }
      return [255, 255, 255];
    };
    const contraste = (a, b) => {
      const [maior, menor] = [luz(a), luz(b)].sort((x, y) => y - x);
      return (maior + 0.05) / (menor + 0.05);
    };
    if (quem === 'teclado') {
      const e = document.activeElement;
      if (e === document.body) return [];
      const linha = getComputedStyle(e);
      const visivel = linha.outlineStyle === 'solid' && parseFloat(linha.outlineWidth) >= 2;
      return [[visivel ? contraste(cor(linha.outlineColor), fundo(e.parentElement)) : 0, e.id || e.textContent.trim()]];
    }
    const medidas = [];
    const textos = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    while (textos.nextNode()) {
      const e = textos.currentNode.parentElement;
      if (!textos.currentNode.data.trim() || !e.checkVisibility()) continue;
      // O nome da etapa fica fora do círculo, sobre o cartão.
      const base = e.matches('.steps i') ? e.closest('.steps') : e;
      medidas.push([contraste(cor(getComputedStyle(e).color), fundo(base)), textos.currentNode.data.trim()]);
    }
    for (const e of document.querySelectorAll('.steps span')) medidas.push([contraste(cor(getComputedStyle(e).color), fundo(e)), 'número da etapa']);
    return medidas;
  }, quem);
  const conferir = (medidas, minimo) => {
    for (const [valor, texto] of medidas) assert(valor >= minimo, `Contraste ${valor.toFixed(2)} em “${texto}”`);
  };
  const conferirTela = async () => {
    conferir(await medir('letras'), 4.5);
    // Uma volta inteira com a tecla Tab: todos os links e botões, mais uma parada fora da página.
    const total = await page.locator('a[href]:visible, button:visible').count();
    const linhas = [];
    for (let i = 0; i <= total; i++) {
      await page.keyboard.press('Tab');
      linhas.push(...await medir('teclado'));
    }
    assert.equal(linhas.length, total);
    conferir(linhas, 3);
  };
  let telas = 0;
  const abrir = async (...botoes) => {
    for (const botao of botoes) await page.click(botao);
    await conferirTela();
    telas++;
  };
  await abrir('#reset');
  await abrir('[data-variant=old]');
  await abrir('[data-variant=new]');
  await abrir('#approve', '#action');
  await abrir('#action');
  await abrir('#action');
  await abrir('[data-scenario=fail]');
  await abrir('[data-scenario=denied]', '#action');
  await abrir('[data-scenario=ok]', '#action');
  await abrir('#mode');
  await page.click('#back');
  console.log(telas + ' telas com letras e linha do teclado visíveis');
}

// Em um celular de 360 × 660, cada botão e link responde ao toque em pelo menos 44 × 44 px, sem ficar com a área do vizinho.
// Enquanto o operador espera a empresa, o botão principal aparece inteiro, sem rolar a tela.
async function conferirToque(page) {
  const medir = () => page.evaluate(() => {
    const alvos = [...document.querySelectorAll('a[href], button')]
      .filter(e => e.checkVisibility() && e.getBoundingClientRect().width > 1);
    return alvos.map(e => {
      e.scrollIntoView({ block: 'center' });
      const r = e.getBoundingClientRect();
      const meio = [r.left + r.width / 2, r.top + r.height / 2];
      // Do meio para fora, conta até onde o toque ainda é deste botão.
      const alcance = (x, y) => {
        let n = 0;
        while (n < 400 && e.contains(document.elementFromPoint(meio[0] + x * (n + 1), meio[1] + y * (n + 1)))) n++;
        return n;
      };
      return [alcance(-1, 0) + alcance(1, 0) + 1, alcance(0, -1) + alcance(0, 1) + 1, e.textContent.trim()];
    });
  });
  let telas = 0;
  const abrir = async (...botoes) => {
    for (const botao of botoes) await page.tap(botao);
    for (const [largura, altura, texto] of await medir()) {
      assert(largura >= 44 && altura >= 44, `Toque de ${largura} × ${altura} px em “${texto}”`);
    }
    telas++;
  };
  await abrir('#reset');
  await abrir('[data-variant=new]');
  await page.evaluate(() => scrollTo(0, 0));
  const botao = await page.locator('#action').boundingBox();
  assert(botao.y + botao.height <= page.viewportSize().height, 'O botão da espera aparece cortado');
  await abrir('#approve', '#action');
  await abrir('#help');
  await abrir('[data-scenario=ok]');
  await abrir('#mode');
  console.log(telas + ' telas com botões fáceis de tocar no celular');
}

async function executar() {
  const browser = await chromium.launch({ channel: 'msedge', headless: true });
  try {
    const page = await browser.newPage({ reducedMotion: 'reduce' });
    const erros = [];
    page.setDefaultTimeout(8000);
    page.on('pageerror', erro => erros.push(erro.message));
    page.on('request', r => {
      if (!r.url().startsWith('file:')) erros.push('Requisição externa');
    });
    await page.goto(pathToFileURL(path.join(__dirname, 'index.html')).href);
    // Ao abrir, aparece a primeira tela, sem nenhuma escolha marcada.
    assert.equal(await page.textContent('#title'), inicio);
    assert.equal(await page.$('[aria-pressed=true]'), null);
    let total = 0;
    for (const [width, height] of tamanhos) {
      await page.setViewportSize({ width, height });
      for (const versao of ['old', 'new']) {
        for (const cenario of Object.keys(finais)) {
          await testar(page, versao, cenario);
          total++;
        }
      }
      console.log(width + ' px · 6 percursos concluídos');
    }
    await conferirContraste(page);
    const celular = await browser.newPage({ viewport: { width: 360, height: 660 }, isMobile: true, hasTouch: true, reducedMotion: 'reduce' });
    await celular.goto(page.url());
    await conferirToque(celular);
    assert.deepEqual(erros, []);
    console.log(total + ' percursos, sem erros de script nem requisições externas.');
  } finally {
    await browser.close();
  }
}

executar().catch(erro => {
  console.error(erro);
  process.exitCode = 1;
});
