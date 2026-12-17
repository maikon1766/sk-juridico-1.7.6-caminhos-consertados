# arquivo: atualizar_codigo.py
# 🔧 Atualizar código antigo — corrige Ollama, Gemini, Monica, Perplexity e outros padrões quebrados.
# Faz CÓPIA do arquivo — o original fica intacto.
import os, sys, shutil, subprocess, re, zipfile, glob, html as H
WIN = os.name == 'nt'
try: sys.stdout.reconfigure(errors='replace'); sys.stderr.reconfigure(errors='replace')
except Exception: pass
CASA = os.path.expanduser('~')
DOWN = os.environ.get('SK_DOWN') or next((p for p in [os.path.join(CASA,'Downloads'),os.path.join(CASA,'storage','downloads'),'/sdcard/Download'] if os.path.isdir(p)), CASA)
def escolher(titulo, tipos=None, varios=False, pasta=False):
    e = os.environ.get('SK_ESCOLHIDOS')
    if e:
        import json as _j; l = _j.loads(e)
        if pasta: return os.path.dirname(l[0]) if l else None
        if tipos and l:
            pats = [p.lower() for t in tipos for p in t[1].split()]
            l2 = [x for x in l if '*.*' in pats or (os.path.splitext(x)[1] and ('*'+os.path.splitext(x)[1].lower()) in pats)]
            if l2: l = l2
            else: return [] if varios else None
        return l if varios else (l[0] if l else None)
    try:
        import tkinter as tk; from tkinter import filedialog
        r = tk.Tk(); r.withdraw(); r.attributes('-topmost', True)
        if pasta: v = filedialog.askdirectory(title=titulo, initialdir=DOWN)
        elif varios: v = list(filedialog.askopenfilenames(title=titulo, initialdir=DOWN, filetypes=tipos or [('Todos','*.*')]))
        else: v = filedialog.askopenfilename(title=titulo, initialdir=DOWN, filetypes=tipos or [('Todos','*.*')])
        r.destroy(); return v or None
    except Exception: return None
def abrir_pasta(p):
    try:
        if WIN: os.startfile(p)
        elif shutil.which('termux-open'): subprocess.run(['termux-open', p])
    except Exception: pass

# ============================================================
# TABELA DE CORREÇÕES
# Cada entrada: (descricao, regex_busca, substituto, flags)
# substituto pode ser string ou None (só avisa, não troca)
# ============================================================
CORRECOES = [
    # --- Ollama ---
    ('Ollama URL errada (porta 11434)',
     r'https?://(?:localhost|127\.0\.0\.1):(?!11434)\d{2,5}(/(?:api|v1)[^"\s]*)?',
     'http://localhost:11434\\1', re.I),
    ('Ollama URL sem porta',
     r'["\`\'](http://(?:localhost|127\.0\.0\.1))(/(?:api|v1)/[^"\`\']+)["\`\']',
     None, re.I),  # só avisa
    ('Ollama endpoint antigo /api/generate em vez de /api/chat',
     r'http://localhost:11434/api/generate',
     'http://localhost:11434/api/chat', 0),
    ('Ollama sem campo model no body',
     r'(fetch\(["\`\']http://localhost:11434)',
     None, re.I),  # só avisa

    # --- Gemini ---
    ('Gemini modelo antigo gemini-pro',
     r'["\`\']gemini-pro["\`\']',
     '"gemini-2.0-flash"', 0),
    ('Gemini modelo antigo 1.5-flash',
     r'["\`\']gemini-1\.5-flash(?:-[\w.]+)?["\`\']',
     '"gemini-2.0-flash"', 0),
    ('Gemini modelo antigo 1.5-pro',
     r'["\`\']gemini-1\.5-pro(?:-[\w.]+)?["\`\']',
     '"gemini-2.0-flash"', 0),
    ('Gemini modelo antigo 2.0',
     r'["\`\']gemini-2\.0-(?!flash)[\w.\-]+["\`\']',
     '"gemini-2.0-flash"', 0),
    ('Gemini SDK antigo @google/generative-ai',
     r'@google/generative-ai',
     None, 0),  # só avisa — troca manual necessária
    ('Gemini URL antiga v1beta com generateContent',
     r'https://generativelanguage\.googleapis\.com/v1beta/models/([^:"\s]+):generateContent\?key=',
     None, 0),  # só avisa

    # --- Monica API ---
    ('Monica URL proxy legado corsproxy.io',
     r'https://corsproxy\.io/\?[^"\s]*monica[^"\s]*',
     None, re.I),  # só avisa — Monica não tem proxy público confiável
    ('Monica URL keyless_legacy',
     r'keyless_legacy_url',
     None, 0),
    ('Monica endpoint errado /v1/chat sem base correta',
     r'https://(?!api\.monica\.im)[^"\s]+/v1/chat/completions[^"\s]*monica[^"\s]*',
     None, re.I),

    # --- Perplexity ---
    ('Perplexity modelo antigo',
     r'["\`\'](?:pplx-7b|pplx-70b|pplx-online|llama-3-sonar-small|llama-3-sonar-large)[^"\`\']*["\`\']',
     '"sonar"', 0),
    ('Perplexity URL errada',
     r'https://(?!api\.perplexity\.ai)[^"\s]+perplexity[^"\s]*',
     None, re.I),

    # --- Claude/Anthropic ---
    ('Claude modelo antigo claude-2 ou claude-instant',
     r'["\`\']claude-(?:2|instant)[^"\`\']*["\`\']',
     '"claude-haiku-4-5"', 0),
    ('Claude modelo antigo claude-3-opus/sonnet/haiku sem versão',
     r'["\`\']claude-3-(?:opus|sonnet|haiku)-20240229["\`\']',
     '"claude-haiku-4-5"', 0),

    # --- OpenAI ---
    ('GPT modelo antigo gpt-3.5',
     r'["\`\']gpt-3\.5[^"\`\']*["\`\']',
     '"gpt-4o-mini"', 0),

    # --- Padrões gerais quebrados ---
    ('fetch sem await (possível bug)',
     r'(?<!await )fetch\(',
     None, 0),
    ('console.log com chave de API (risco)',
     r'console\.log\([^)]*(?:key|token|secret|senha|password)[^)]*\)',
     None, re.I),
]

EXT = ('.html','.htm','.js','.jsx','.ts','.tsx','.py','.mjs')

def processar(caminho, texto):
    trocas = []
    avisos = []
    novo = texto
    for desc, pat, sub, flags in CORRECOES:
        try:
            achou = list(re.finditer(pat, novo, flags))
            if not achou: continue
            if sub is not None:
                novo, n = re.subn(pat, sub, novo, flags=flags)
                if n: trocas.append('%s: %d troca(s)' % (desc, n))
            else:
                for m in achou:
                    lin = novo.count('\n', 0, m.start()) + 1
                    avisos.append('AVISO linha %d: %s — trecho: %s' % (lin, desc, m.group(0)[:80]))
        except Exception as e:
            avisos.append('ERRO ao processar padrão "%s": %s' % (desc, str(e)[:60]))
    return novo, trocas, avisos

# Escolher arquivos
arqs_escolhidos = escolher('Escolha os arquivos para atualizar (HTML, JS, PY) ou Cancelar para pasta/ZIP',
    [('Código','*.html *.htm *.js *.jsx *.ts *.tsx *.py'),('Todos','*.*')], varios=True)
pasta_escolhida = None
zip_escolhido = None
if not arqs_escolhidos:
    resp = escolher('Escolha a PASTA ou Cancelar para ZIP', pasta=True)
    if resp: pasta_escolhida = resp
    else:
        zip_escolhido = escolher('Escolha o .zip', [('ZIP','*.zip')])
        if not zip_escolhido:
            zs = sorted(glob.glob(os.path.join(DOWN,'*.zip')), key=os.path.getmtime)
            if zs: zip_escolhido = zs[-1]; print('Usei o .zip mais novo:', zip_escolhido)

# Montar lista de (caminho_relativo, texto)
entradas = []
if arqs_escolhidos:
    for a in arqs_escolhidos:
        try: entradas.append((os.path.basename(a), open(a, encoding='utf-8', errors='replace').read(), a))
        except Exception as e: print('! erro ao ler', a, str(e)[:60])
elif pasta_escolhida:
    for raiz, ds, fs in os.walk(pasta_escolhida):
        ds[:] = [d for d in ds if d not in ('node_modules','.git','dist','build')]
        for f in fs:
            if f.lower().endswith(EXT):
                c = os.path.join(raiz, f)
                rel = os.path.relpath(c, pasta_escolhida).replace('\\','/')
                try: entradas.append((rel, open(c, encoding='utf-8', errors='replace').read(), c))
                except Exception: pass
elif zip_escolhido:
    with zipfile.ZipFile(zip_escolhido) as zz:
        for n in zz.namelist():
            if n.endswith('/') or 'node_modules' in n: continue
            if n.lower().endswith(EXT):
                try: entradas.append((n, zz.read(n).decode('utf-8','replace'), None))
                except Exception: pass

if not entradas: print('Nenhum arquivo encontrado.'); print('PRONTO'); sys.exit()

# Processar e salvar
nome_base = 'codigo-atualizado'
if arqs_escolhidos: nome_base = os.path.splitext(os.path.basename(arqs_escolhidos[0]))[0] + '-atualizado'
elif pasta_escolhida: nome_base = os.path.basename(pasta_escolhida.rstrip('/\\')) + '-atualizado'
elif zip_escolhido: nome_base = os.path.splitext(os.path.basename(zip_escolhido))[0] + '-atualizado'

saida = os.path.join(DOWN, nome_base); os.makedirs(saida, exist_ok=True)
rel_geral = []
total_trocas = 0; total_avisos = 0

for rel, texto, orig in entradas:
    novo, trocas, avisos = processar(rel, texto)
    total_trocas += len(trocas); total_avisos += len(avisos)
    dest = os.path.join(saida, rel)
    os.makedirs(os.path.dirname(dest) if os.path.dirname(dest) else saida, exist_ok=True)
    open(dest, 'w', encoding='utf-8').write(novo)
    if trocas or avisos:
        print('\n[%s]' % rel)
        for t in trocas: print('  ✅', t)
        for a in avisos: print('  ⚠️ ', a)
    rel_geral.append((rel, trocas, avisos))

# Relatório HTML
linhas_rel = []
for rel, trocas, avisos in rel_geral:
    if not trocas and not avisos: continue
    linhas_rel.append('<h3>%s</h3><ul>' % H.escape(rel))
    for t in trocas: linhas_rel.append('<li style="color:#16a34a">✅ %s</li>' % H.escape(t))
    for a in avisos: linhas_rel.append('<li style="color:#d97706">⚠️ %s</li>' % H.escape(a))
    linhas_rel.append('</ul>')
pag = ('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
    '<title>Atualização</title><style>body{font:15px/1.5 system-ui;max-width:860px;margin:0 auto;padding:14px}'
    'h3{font-size:15px;margin-top:18px;border-bottom:1px solid #eee}li{font-size:13px}</style>'
    '<h1>🔧 Relatório de atualização</h1>'
    '<p>%d arquivo(s) · <b style="color:#16a34a">%d troca(s) automática(s)</b> · <b style="color:#d97706">%d aviso(s) manual(is)</b></p>'
    '<p>Os arquivos atualizados estão na pasta abaixo. Os originais não foram mexidos.</p>%s') % (
    len(entradas), total_trocas, total_avisos, ''.join(linhas_rel) or '<p style="color:green">✅ Nada precisou ser atualizado.</p>')
open(os.path.join(saida,'RELATORIO.html'),'w',encoding='utf-8').write(pag)
print('\n=== RESUMO ===')
print('Arquivos processados:', len(entradas))
print('Trocas automáticas:', total_trocas)
print('Avisos (precisam de ajuste manual):', total_avisos)
print('Arquivos atualizados em:', saida)
print('Abra RELATORIO.html para ver o que mudou.')
abrir_pasta(saida)
print('PRONTO')
