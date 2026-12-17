/* ⚖️ SK Jurídico 1.7 para PC (.exe) — o programa liga o MOTOR (servidor) SOZINHO, por dentro.
   Antes: abrir só a tela dava "não existe servidor" em tudo, porque o motor (dist/server) precisava
   ser ligado num terminal. Agora: abriu o programa → ele liga o motor → espera ficar pronto → mostra a tela.
   - Os dados ficam em C:\Users\<você>\SK-Juridico\dados (fácil de achar e de copiar para o HD).
   - Sem banco (Neon/Supabase), salva num arquivo nessa pasta. Com banco: Configurações → cole o endereço.
   - A voz Francisco grátis também liga junto (127.0.0.1:7790).
   - Registro do que aconteceu: SK-Juridico\registro.txt (mande para a IA se der erro). */
const { app, BrowserWindow, shell, dialog } = require('electron');
const path = require('path');
const fs = require('fs');
const http = require('http');
const net = require('net');
const { fork } = require('child_process');

const SO_TESTAR = process.env.TESTE_SAIR === '1';
if (!SO_TESTAR && !app.requestSingleInstanceLock()) { app.quit(); return; }

const CASA = process.env.DADOS_EM || path.join(app.getPath('home'), 'SK-Juridico');
const DADOS = path.join(CASA, 'dados');
try { fs.mkdirSync(DADOS, { recursive: true }); } catch {}
const REGISTRO = path.join(CASA, 'registro.txt');
const log = (...a) => { const l = new Date().toLocaleString('pt-BR') + ' ' + a.map((x) => (x instanceof Error ? x.stack : String(x))).join(' '); try { fs.appendFileSync(REGISTRO, l + '\n'); } catch {} console.log(l); };
process.on('uncaughtException', (e) => log('ERRO:', e));

const RAIZ = path.join(__dirname, '..');
const MOTOR = path.join(RAIZ, 'dist', 'server', 'index.mjs');
const TELA = path.join(RAIZ, 'dist', 'public');
let motor = null, porta = 0, saindo = false;

function portaLivre(inicio) {
  return new Promise((ok) => {
    const tentar = (p) => { if (p > inicio + 30) return ok(0); const s = net.createServer(); s.once('error', () => tentar(p + 1)); s.listen(p, '127.0.0.1', () => s.close(() => ok(p))); };
    tentar(inicio);
  });
}
function responde(url) { return new Promise((ok) => { const r = http.get(url, (res) => { res.resume(); ok(res.statusCode); }); r.on('error', () => ok(0)); r.setTimeout(3000, () => { r.destroy(); ok(0); }); }); }
async function esperarPronto(segundos) {
  const fim = Date.now() + segundos * 1000;
  while (Date.now() < fim) {
    if (!motor || motor.exitCode != null) return false;
    const c = await responde('http://127.0.0.1:' + porta + '/api/health');
    if (c && c < 500) return true;
    await new Promise((r) => setTimeout(r, 700));
  }
  return false;
}

async function ligarMotor() {
  if (!fs.existsSync(MOTOR)) { log('⚠ Não achei o motor em ' + MOTOR + ' (falta "npm run build").'); return false; }
  porta = await portaLivre(8080);
  if (!porta) { log('⚠ Nenhuma porta livre entre 8080 e 8110.'); return false; }
  const env = Object.assign({}, process.env, {
    ELECTRON_RUN_AS_NODE: '1',
    PORT: String(porta), NODE_ENV: 'production', LOCAL_MODE: '1', ELECTRON_MODE: '1',
    ELECTRON_DATA_PATH: DADOS, LOCAL_DATA_FILE: path.join(DADOS, 'sk-juridico-local-data.json'),
    PASTA_TELA: TELA,
  });
  // configurações guardadas pelo app (endereço do banco etc.) ficam em dados/.env, se você quiser
  const envArq = path.join(DADOS, '.env');
  if (fs.existsSync(envArq)) for (const linha of fs.readFileSync(envArq, 'utf8').split(/\r?\n/)) { const m = /^\s*([A-Z0-9_]+)\s*=\s*(.*)$/.exec(linha); if (m) env[m[1]] = m[2].replace(/^["']|["']$/g, ''); }
  log('⚖️ Ligando o motor na porta ' + porta + ' · dados em ' + DADOS);
  motor = fork(MOTOR, [], { cwd: DADOS, env, stdio: ['ignore', 'pipe', 'pipe', 'ipc'], windowsHide: true });
  const anotar = (d) => String(d).split(/\r?\n/).filter(Boolean).forEach((l) => log('[motor] ' + l.slice(0, 500)));
  motor.stdout.on('data', anotar); motor.stderr.on('data', anotar);
  motor.on('exit', (c) => { log('motor parou (código ' + c + ')'); if (!saindo && !SO_TESTAR) avisarQueda(c); });
  return esperarPronto(90);
}

function avisarQueda(c) {
  const w = BrowserWindow.getAllWindows()[0];
  dialog.showMessageBox(w || null, { type: 'warning', title: 'SK Jurídico', message: 'O motor do jurídico parou (código ' + c + ').', detail: 'Feche e abra o programa de novo. Se continuar, mande para a IA o arquivo:\n' + REGISTRO, buttons: ['Abrir o registro', 'OK'] }).then((r) => { if (r.response === 0) shell.openPath(REGISTRO); }).catch(() => {});
}

async function abrir() {
  const pronto = await ligarMotor();
  try { require('./voz.cjs').ligar({ log }); } catch (e) { log('voz: ' + e.message); }
  if (SO_TESTAR) {
    const tela = pronto ? await responde('http://127.0.0.1:' + porta + '/') : 0;
    log('TESTE: motor=' + (pronto ? 'ok' : 'NAO') + ' tela=' + tela);
    saindo = true; try { motor && motor.kill(); } catch {}
    setTimeout(() => app.exit(pronto && tela === 200 ? 0 : 1), 500); return;
  }
  const win = new BrowserWindow({ width: 1280, height: 860, minWidth: 360, backgroundColor: '#0f172a', autoHideMenuBar: true, title: 'SK Jurídico', icon: path.join(TELA, 'icon-512.png') });
  win.maximize();
  win.webContents.setWindowOpenHandler(({ url }) => { if (/^https?:/.test(url) && !url.startsWith('http://127.0.0.1:' + porta)) { shell.openExternal(url); return { action: 'deny' }; } return { action: 'allow' }; });
  // 1.7.4: barrinha ⬅ ➡ 🔍 (voltar, avançar, aumentar/diminuir a tela) e o tamanho da tela fica guardado
  const ZOOM_ARQ = path.join(CASA, 'tamanho-da-tela.txt');
  let zoom = 1.15;
  try { const z = parseFloat(fs.readFileSync(ZOOM_ARQ, 'utf8')); if (z >= 0.6 && z <= 2.5) zoom = z; } catch {}
  const mudarZoom = (d) => { zoom = d === 0 ? 1.15 : Math.min(2.5, Math.max(0.6, Math.round((zoom + d) * 100) / 100)); win.webContents.setZoomFactor(zoom); try { fs.writeFileSync(ZOOM_ARQ, String(zoom)); } catch {} };
  const BARRA = `(function(){if(document.getElementById('sk-barra'))return;var b=document.createElement('div');b.id='sk-barra';b.style.cssText='position:fixed;left:8px;bottom:8px;z-index:2147483647;display:flex;gap:4px;background:rgba(15,23,42,.85);border:1px solid #2b3a5c;border-radius:12px;padding:4px';
[['⬅','Voltar',function(){history.back()}],['➡','Avançar',function(){history.forward()}],['🔍−','Diminuir a tela',function(){console.log('__sk_zoom-')}],['🔍+','Aumentar a tela',function(){console.log('__sk_zoom+')}]].forEach(function(x){var k=document.createElement('button');k.textContent=x[0];k.title=x[1];k.style.cssText='background:#1e2b48;color:#fff;border:0;border-radius:9px;padding:8px 11px;font:15px system-ui;cursor:pointer';k.onclick=x[2];b.appendChild(k)});document.body.appendChild(b)})()`;
  win.webContents.on('did-finish-load', () => { win.webContents.setZoomFactor(zoom); win.webContents.executeJavaScript(BARRA).catch(() => {}); });
  win.webContents.on('did-navigate-in-page', () => { win.webContents.executeJavaScript(BARRA).catch(() => {}); });
  win.webContents.on('console-message', (_e, _nivel, msg) => { if (msg === '__sk_zoom+') mudarZoom(0.1); else if (msg === '__sk_zoom-') mudarZoom(-0.1); });
  win.webContents.on('before-input-event', (e, i) => {
    if (i.type !== 'keyDown') return;
    if (i.control && (i.key === '+' || i.key === '=')) { mudarZoom(0.1); e.preventDefault(); }
    else if (i.control && i.key === '-') { mudarZoom(-0.1); e.preventDefault(); }
    else if (i.control && i.key === '0') { mudarZoom(0); e.preventDefault(); }
    else if (i.alt && i.key === 'ArrowLeft') { win.webContents.goBack(); e.preventDefault(); }
    else if (i.alt && i.key === 'ArrowRight') { win.webContents.goForward(); e.preventDefault(); }
  });
  if (pronto) win.loadURL('http://127.0.0.1:' + porta + '/');
  else win.loadURL('data:text/html;charset=utf-8,' + encodeURIComponent('<body style="font:16px system-ui;background:#0f172a;color:#e6edf8;padding:24px"><h2>⚠ O motor do jurídico não ligou</h2><p>Feche e abra o programa de novo. Se continuar, mande para a IA o arquivo:</p><p><b>' + REGISTRO.replace(/</g, '&lt;') + '</b></p></body>'));
}

app.whenReady().then(abrir);
app.on('second-instance', () => { const w = BrowserWindow.getAllWindows()[0]; if (w) { if (w.isMinimized()) w.restore(); w.focus(); } });
app.on('before-quit', () => { saindo = true; try { motor && motor.kill(); } catch {} });
app.on('window-all-closed', () => app.quit());
