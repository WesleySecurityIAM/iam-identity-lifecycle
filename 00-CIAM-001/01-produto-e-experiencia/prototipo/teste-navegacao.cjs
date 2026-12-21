// Executar com Node.js e Playwright instalado. O protótipo em si depende só do navegador.
const assert = require('node:assert/strict');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require('playwright');

const tamanhos = [[320, 640], [390, 844], [820, 1000], [1366, 768], [1440, 900]];
const finais = { ok: 'Acesso recuperado', fail: 'Verificação sem sucesso', denied: 'Acesso indisponível' };
// Só a leitura permitida completa a barra. Falha e recusa marcam a etapa interrompida.
const barras = { ok: 'on,on,on,on,on', fail: 'on,on,on,warn,', denied: 'on,on,on,on,stop' };

async function testar(page, versao, cenario) {
  const agir = () => page.click('#action');
  const titulo = () => page.textContent('#title');
  const simbolo = () => page.getAttribute('#symbol', 'href');
  const barra = () => page.$$eval('.steps span', etapas => etapas.map(e => e.className).join(','));
  const cabeNaTela = () => page.evaluate(() => document.documentElement.scrollWidth <= innerWidth);

  await page.click('#reset');
  await page.check('input[value=' + cenario + ']');
  await page.selectOption('#variant', versao);
  assert(await cabeNaTela());
  await agir();
  await page.click('#mode');
  assert.equal(await page.isVisible('aside'), false);
  const espera = versao === 'old' ? 'Pedido em análise' : 'Aguardando liberação';
  assert.equal(await titulo(), espera);
  assert.equal(await page.textContent('#action span'),
    versao === 'old' ? 'Continuar recuperação' : 'Consultar andamento');
  assert(await cabeNaTela());
  await agir();
  assert.equal(await titulo(), espera);
  assert.match(await page.textContent('#feedback'), /aguarda/);
  await page.click('#help');
  assert(await page.isVisible('#helpText'));
  await page.click('#help');
  if (versao === 'old') {
    await page.keyboard.press('Alt+a');
  } else {
    await page.click('#mode');
    await page.click('#approve');
    await page.click('#mode');
  }
  await agir();
  // A aprovação devolve a ação ao operador, sem o símbolo reservado ao acesso recuperado.
  assert.equal(await titulo(), 'Falta um passo: confirme sua identidade');
  assert.notEqual(await simbolo(), '#check');
  assert.equal(await barra(), 'on,on,on,,');
  await agir();
  assert.equal(await titulo(), 'Verifique sua identidade');
  await agir();
  if (cenario !== 'fail') {
    assert.equal(await titulo(), 'Identidade verificada');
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
  } else {
    assert((await page.textContent('#feedback')).length > 0);
  }
  await page.click('#mode');
}

async function executar() {
  const browser = await chromium.launch({ channel: 'msedge', headless: true });
  try {
    const page = await browser.newPage();
    const erros = [];
    page.setDefaultTimeout(8000);
    page.on('pageerror', erro => erros.push(erro.message));
    page.on('request', r => {
      if (!r.url().startsWith('file:')) erros.push('Requisição externa');
    });
    await page.goto(pathToFileURL(path.join(__dirname, 'index.html')).href);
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
