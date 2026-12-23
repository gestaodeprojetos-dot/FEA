/**
 * FEA · Raio-X de marketing · Elite Experience
 * Webhook da página https://lp.joaopithon.com.br/elite-experience/raio-x/
 *
 * Onde colar: na planilha "FEA · Raio-X Elite Experience · Respostas", menu Extensões > Apps Script.
 * Implantar: Implantar > Nova implantação > App da Web, Executar como "Eu", Acesso "Qualquer pessoa".
 *
 * doPost: recebe o JSON que a página envia (src/scripts/raio-x.js, função submit) e grava uma linha
 *         na aba "Respostas", colunas A a Y, na ordem do briefing.
 * doGet:  devolve só agregados da sessão pedida (?s=aula1, ?s=aula2, ?s=teste) para o telão:
 *         média de cada pilar, contador de respostas, nota média e pilar mais baixo. Nenhum dado individual.
 *
 * CORS: o App da Web do Apps Script não responde ao preflight (OPTIONS). A página precisa enviar
 * com Content-Type "text/plain;charset=UTF-8" (requisição simples, sem preflight). A resposta do
 * ContentService já sai com Access-Control-Allow-Origin: *, então o fetch da página lê "ok".
 *
 * Payload que a página envia (JSON no corpo):
 *   evento, lead_id, enviado_em, pagina, sessao, nome, whatsapp, email,
 *   respostas[12] (0, 1 ou 2), pilares[6] (0 a 4), total (0 a 100), pilarMaisFraco,
 *   utm_source, utm_medium, utm_campaign, utm_term, utm_content, xcod,
 *   page_url, referrer, user_agent, tempo_total_seg
 */

const ABA = 'Respostas';
const ABA_CONTROLE = 'Controle';       // lead_id, UTMs e dados técnicos (fora das colunas A a Y)
const GRAVAR_CONTROLE = true;
const PILARES = ['Público', 'Diferencial', 'Vitrine', 'Atenção', 'Confiança', 'Conversa'];
const CACHE_TELAO_SEG = 3;             // o telão pede a cada 5 s; 3 s de cache protegem a cota
const CACHE_LEAD_SEG = 21600;          // 6 h: evita linha duplicada quando a página tenta de novo

const CABECALHO = [
  'Data e hora', 'Sessão', 'Nome', 'WhatsApp', 'E-mail',
  'P1 Público', 'P2 Público', 'P3 Diferencial', 'P4 Diferencial', 'P5 Vitrine', 'P6 Vitrine',
  'P7 Atenção', 'P8 Atenção', 'P9 Confiança', 'P10 Confiança', 'P11 Conversa', 'P12 Conversa',
  'Público', 'Diferencial', 'Vitrine', 'Atenção', 'Confiança', 'Conversa',
  'Nota geral (%)', 'Pilar mais fraco'
];
const CABECALHO_CONTROLE = [
  'Data e hora', 'lead_id', 'Sessão', 'utm_source', 'utm_medium', 'utm_campaign', 'utm_term',
  'utm_content', 'xcod', 'page_url', 'referrer', 'user_agent', 'tempo_total_seg', 'enviado_em (navegador)'
];

/* ===================== Gravação ===================== */

function doPost(e) {
  let d;
  try {
    d = lerPayload_(e);
  } catch (err) {
    return json_({ ok: false, erro: 'payload_invalido' });
  }

  const respostas = normalizarRespostas_(d.respostas);
  if (!respostas) return json_({ ok: false, erro: 'respostas_invalidas' });

  // Recalcula no servidor (mesma regra da página) para a planilha nunca ficar incoerente.
  const calc = calcular_(respostas);
  const sessao = texto_(d.sessao).toLowerCase();
  const leadId = texto_(d.lead_id);

  const cache = CacheService.getScriptCache();
  if (leadId && cache.get('lead:' + leadId)) return json_({ ok: true, duplicado: true });

  const lock = LockService.getScriptLock();
  if (!lock.tryLock(25000)) return json_({ ok: false, erro: 'ocupado' });
  try {
    if (leadId && cache.get('lead:' + leadId)) return json_({ ok: true, duplicado: true });

    const ss = SpreadsheetApp.getActive();
    const aba = garantirAba_(ss, ABA, CABECALHO);
    const agora = new Date();

    const linha = [
      agora,                         // A Data e hora
      seguro_(sessao),               // B Sessão
      seguro_(texto_(d.nome)),       // C Nome
      seguro_(texto_(d.whatsapp)),   // D WhatsApp (vem como +55...; o apóstrofo impede virar fórmula ou número)
      seguro_(texto_(d.email))       // E E-mail
    ]
      .concat(respostas)             // F a Q: 12 respostas (0, 1 ou 2)
      .concat(calc.pilares)          // R a W: 6 pilares (0 a 4)
      .concat([calc.total, PILARES[calc.fraco]]); // X nota geral %, Y pilar mais fraco

    aba.getRange(aba.getLastRow() + 1, 1, 1, linha.length).setValues([linha]);

    if (GRAVAR_CONTROLE) {
      const ctl = garantirAba_(ss, ABA_CONTROLE, CABECALHO_CONTROLE);
      ctl.getRange(ctl.getLastRow() + 1, 1, 1, CABECALHO_CONTROLE.length).setValues([[
        agora, seguro_(leadId), seguro_(sessao),
        seguro_(texto_(d.utm_source)), seguro_(texto_(d.utm_medium)), seguro_(texto_(d.utm_campaign)),
        seguro_(texto_(d.utm_term)), seguro_(texto_(d.utm_content)), seguro_(texto_(d.xcod)),
        seguro_(texto_(d.page_url)), seguro_(texto_(d.referrer)), seguro_(texto_(d.user_agent)),
        Number(d.tempo_total_seg) || 0, seguro_(texto_(d.enviado_em))
      ]]);
    }

    SpreadsheetApp.flush();
    if (leadId) cache.put('lead:' + leadId, '1', CACHE_LEAD_SEG);
    cache.remove('telao:' + sessao);
  } finally {
    lock.releaseLock();
  }
  return json_({ ok: true });
}

/* ===================== Telão ===================== */

function doGet(e) {
  const sessao = texto_(e && e.parameter && e.parameter.s).toLowerCase();
  const cache = CacheService.getScriptCache();
  const chave = 'telao:' + sessao;
  const emCache = cache.get(chave);
  if (emCache) return json_(JSON.parse(emCache));

  const aba = SpreadsheetApp.getActive().getSheetByName(ABA);
  const ultima = aba ? aba.getLastRow() : 0;
  // Lê só B (sessão) e R a X (pilares e nota): nome, WhatsApp e e-mail nunca são lidos aqui.
  const sess = ultima > 1 ? aba.getRange(2, 2, ultima - 1, 1).getValues() : [];
  const nums = ultima > 1 ? aba.getRange(2, 18, ultima - 1, 7).getValues() : [];

  const somas = [0, 0, 0, 0, 0, 0];
  let somaTotal = 0, n = 0;
  for (let i = 0; i < nums.length; i++) {
    if (sessao && String(sess[i][0]).trim().toLowerCase() !== sessao) continue;
    for (let p = 0; p < 6; p++) somas[p] += Number(nums[i][p]) || 0;
    somaTotal += Number(nums[i][6]) || 0;
    n++;
  }
  const medias = somas.map(s => n ? arred_(s / n, 2) : 0);
  let baixo = 0;
  for (let p = 1; p < 6; p++) if (medias[p] < medias[baixo]) baixo = p; // empate: vale o primeiro da ordem

  const saida = {
    ok: true,
    sessao: sessao,
    n: n,
    pilares: PILARES,
    medias: medias,                         // 0 a 4, na ordem de PILARES
    total: n ? arred_(somaTotal / n, 1) : 0, // nota geral média, em %
    pilarMaisBaixo: n ? PILARES[baixo] : null,
    pilarMaisBaixoIndice: n ? baixo : null,
    atualizadoEm: new Date().toISOString()
  };
  cache.put(chave, JSON.stringify(saida), CACHE_TELAO_SEG);
  return json_(saida);
}

/* ===================== Apoio ===================== */

function lerPayload_(e) {
  if (e && e.postData && e.postData.contents) {
    const bruto = e.postData.contents;
    try { return JSON.parse(bruto); } catch (err) { /* pode ser formulário */ }
  }
  // Alternativa: envio como formulário com um campo "payload" contendo o JSON.
  if (e && e.parameter && e.parameter.payload) return JSON.parse(e.parameter.payload);
  throw new Error('sem payload');
}

function normalizarRespostas_(r) {
  if (!Array.isArray(r) || r.length !== 12) return null;
  const out = r.map(Number);
  return out.every(v => v === 0 || v === 1 || v === 2) ? out : null;
}

function calcular_(respostas) {
  const pilares = [];
  for (let i = 0; i < 6; i++) pilares.push(respostas[2 * i] + respostas[2 * i + 1]);
  const total = Math.round(pilares.reduce((a, b) => a + b, 0) / 24 * 100);
  let fraco = 0;
  for (let i = 1; i < 6; i++) if (pilares[i] < pilares[fraco]) fraco = i;
  return { pilares: pilares, total: total, fraco: fraco };
}

function garantirAba_(ss, nome, cabecalho) {
  let aba = ss.getSheetByName(nome);
  if (!aba) aba = ss.insertSheet(nome);
  if (aba.getLastRow() === 0) {
    aba.getRange(1, 1, 1, cabecalho.length).setValues([cabecalho]).setFontWeight('bold');
    aba.setFrozenRows(1);
  }
  return aba;
}

function texto_(v) { return v === undefined || v === null ? '' : String(v).trim().slice(0, 500); }

// Texto que começa com = + - @ vira fórmula no Sheets: o apóstrofo grava como texto puro.
function seguro_(v) { return /^[=+\-@]/.test(v) ? "'" + v : v; }

function arred_(v, casas) { const f = Math.pow(10, casas); return Math.round(v * f) / f; }

function json_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}

/* Rodar uma vez pelo editor (Executar > configurar) para criar as abas e autorizar o script. */
function configurar() {
  const ss = SpreadsheetApp.getActive();
  // A planilha criada pelo Drive veio com a aba "Untitled" já com o cabeçalho A a Y: renomeia em vez de criar outra.
  const primeira = ss.getSheets()[0];
  if (!ss.getSheetByName(ABA) && String(primeira.getRange('A1').getValue()) === CABECALHO[0]) {
    primeira.setName(ABA);
    primeira.setFrozenRows(1);
    primeira.getRange(1, 1, 1, CABECALHO.length).setFontWeight('bold');
  }
  garantirAba_(ss, ABA, CABECALHO);
  if (GRAVAR_CONTROLE) garantirAba_(ss, ABA_CONTROLE, CABECALHO_CONTROLE);
  ss.setSpreadsheetTimeZone('America/Sao_Paulo');
}
