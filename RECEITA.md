# 🧬 Receita para recriar: SK Jurídico — Assistente IA

_Gerada sem IA, lendo 294 arquivo(s). Serve para remontar este app como HTML modular — com qualquer IA, um arquivo por vez._

## 1. O que é

- **Nome:** SK Jurídico — Assistente IA
- **Partes de código:** 246 (114 tela, 97 logica, 28 servidor, 2 dados, 5 estilo)
- **Tem servidor (rotas /api):** sim — veja o passo do servidor
- **Peças de fora (bibliotecas):** @capacitor/cli, @google/genai, @radix-ui/react-accordion, @radix-ui/react-alert-dialog, @radix-ui/react-aspect-ratio, @radix-ui/react-avatar, @radix-ui/react-checkbox, @radix-ui/react-collapsible, @radix-ui/react-context-menu, @radix-ui/react-dialog, @radix-ui/react-dropdown-menu, @radix-ui/react-hover-card, @radix-ui/react-label, @radix-ui/react-menubar, @radix-ui/react-navigation-menu, @radix-ui/react-popover, @radix-ui/react-progress, @radix-ui/react-radio-group, @radix-ui/react-scroll-area, @radix-ui/react-select, @radix-ui/react-separator, @radix-ui/react-slider, @radix-ui/react-slot, @radix-ui/react-switch, @radix-ui/react-tabs, @radix-ui/react-toast, @radix-ui/react-toggle, @radix-ui/react-toggle-group, @radix-ui/react-tooltip, @shared/modelos-ia…

## 2. Estrutura modular proposta

```
index.html            ← a página; chama os módulos NA ORDEM
css/app.css           ← o visual
js/00-core.js         ← a "locomotiva": cria window.APP (registrar, guardar, avisar)
js/10-schema.js       ← dados (era shared/schema.ts)
js/15-db.js           ← dados (era shared/db.ts)
js/20-build-server.js ← logica (era build-server.mjs)
js/25-capacitor-config.js← logica (era capacitor.config.ts)
js/30-cacador-erros.js← 🐞 CAÇADOR DE ERROS — só observa, não muda nada no Jurídico. Anota soz (era client/public/cacador-erros.js)
js/35-base.js         ← Meu Chat — 00-base.js: peças comuns (MC) (era client/public/ferramentas/meu-chat/js/00-base.js)
js/40-banco.js        ← Meu Chat — 10-banco.js: onde tudo fica guardado (IndexedDB do aparelho (era client/public/ferramentas/meu-chat/js/10-banco.js)
js/45-provedores.js   ← Meu Chat — 20-provedores.js: conversar com as IAs (Gemini, Groq, OpenR (era client/public/ferramentas/meu-chat/js/20-provedores.js)
js/50-memoria.js      ← Meu Chat — 30-memoria.js: 🧠 a memória que vai junto em TODA conversa. (era client/public/ferramentas/meu-chat/js/30-memoria.js)
js/55-contextos.js    ← Meu Chat — 33-contextos.js: 📌 CONTEXTOS — "cartões" de assunto que vo (era client/public/ferramentas/meu-chat/js/33-contextos.js)
js/60-jeito.js        ← Meu Chat — 35-jeito.js: 🎭 O JEITO DE CADA IA. Para não ter "mudança d (era client/public/ferramentas/meu-chat/js/35-jeito.js)
js/65-voz.js          ← Meu Chat — 40-voz.js: 🎤 falar (ditado) e 🔊 ouvir a resposta. 🔊 DOIS (era client/public/ferramentas/meu-chat/js/40-voz.js)
js/70-internet.js     ← Meu Chat — 50-internet.js: 🌐 pesquisar e 🔗 ler links. - Gemini e Cla (era client/public/ferramentas/meu-chat/js/50-internet.js)
js/75-previa.js       ← Meu Chat — 60-previa.js: 👁 ver o código funcionando, na hora. - HTML: (era client/public/ferramentas/meu-chat/js/60-previa.js)
js/80-texto.js        ← Meu Chat — 70-texto.js: mostra a resposta da IA bonitinha (negrito, li (era client/public/ferramentas/meu-chat/js/70-texto.js)
js/85-chat.js         ← Meu Chat — 80-chat.js: a conversa (mensagens, fotos, mandar, parar, li (era client/public/ferramentas/meu-chat/js/80-chat.js)
js/90-config.js       ← Meu Chat — 85-config.js: ⚙️ chaves das IAs, modelo, busca, voz, instru (era client/public/ferramentas/meu-chat/js/85-config.js)
js/91-cofre.js        ← Meu Chat — 87-cofre.js: 🔐 Cofre de chaves. Mostra cada chave guardada (era client/public/ferramentas/meu-chat/js/87-cofre.js)
js/92-backup.js       ← Meu Chat — 90-backup.js: 💾 backup de tudo (conversas + memória + ajus (era client/public/ferramentas/meu-chat/js/90-backup.js)
js/93-ponte-lab.js    ← 🔬 Ponte com o Laboratório: quando o Meu Chat está DENTRO do Laboratór (era client/public/ferramentas/meu-chat/js/95-ponte-lab.js)
js/94-cofre-arquivo.js← 🔐 Arquivo de chaves do Maikon — o MESMO formato no Mini SK, no Meu Ch (era client/public/ferramentas/meu-chat/js/lib/cofre-arquivo.js)
js/95-guia-maikon.js  ← 🧭 Guia das ferramentas do Maikon — o MESMO texto em todos os apps (Mi (era client/public/ferramentas/meu-chat/js/lib/guia-maikon.js)
js/96-voz-francisco.js← !/usr/bin/env python3 -*- coding: utf-8 -*- (era client/public/ferramentas/meu-chat/voz-francisco.py)
js/97-ai-code-studio.js← Ferramenta do Caça-Bug — gerada a partir do HTML original (não edite a (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/ai-code-studio.js)
js/98-analisador-universal.js← Ferramenta do Caça-Bug — gerada a partir do HTML original (não edite a (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/analisador-universal.js)
js/98-cirurgiao.js    ← Ferramenta do Caça-Bug — gerada a partir do HTML original (não edite a (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/cirurgiao.js)
js/98-gerador-eas.js  ← Ferramenta do Caça-Bug — gerada a partir do HTML original (não edite a (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/gerador-eas.js)
js/98-limpador.js     ← Ferramenta do Caça-Bug — gerada a partir do HTML original (não edite a (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/limpador.js)
js/98-base.js         ← Meu Chat — 00-base.js: peças comuns (MC) (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/00-base.js)
js/98-banco.js        ← Meu Chat — 10-banco.js: onde tudo fica guardado (IndexedDB do aparelho (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/10-banco.js)
js/98-provedores.js   ← Meu Chat — 20-provedores.js: conversar com as IAs (Gemini, Groq, OpenR (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/20-provedores.js)
js/98-memoria.js      ← Meu Chat — 30-memoria.js: 🧠 a memória que vai junto em TODA conversa. (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/30-memoria.js)
js/98-voz.js          ← Meu Chat — 40-voz.js: 🎤 falar (ditado) e 🔊 ouvir a resposta. 🔊 DOIS (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/40-voz.js)
js/98-internet.js     ← Meu Chat — 50-internet.js: 🌐 pesquisar e 🔗 ler links. - Gemini e Cla (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/50-internet.js)
js/98-previa.js       ← Meu Chat — 60-previa.js: 👁 ver o código funcionando, na hora. - HTML: (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/60-previa.js)
js/98-texto.js        ← Meu Chat — 70-texto.js: mostra a resposta da IA bonitinha (negrito, li (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/70-texto.js)
js/98-chat.js         ← Meu Chat — 80-chat.js: a conversa (mensagens, fotos, mandar, parar, li (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/80-chat.js)
js/98-config.js       ← Meu Chat — 85-config.js: ⚙️ chaves das IAs, modelo, busca, voz, instru (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/85-config.js)
js/98-cofre.js        ← Meu Chat — 87-cofre.js: 🔐 Cofre de chaves. Mostra cada chave guardada (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/87-cofre.js)
js/98-backup.js       ← Meu Chat — 90-backup.js: 💾 backup de tudo (conversas + memória + ajus (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/90-backup.js)
js/98-ponte-lab.js    ← 🔬 Ponte com o Laboratório: quando o Meu Chat está DENTRO do Laboratór (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/95-ponte-lab.js)
js/98-cofre-arquivo.js← 🔐 Arquivo de chaves do Maikon — o MESMO formato no Mini SK, no Meu Ch (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/lib/cofre-arquivo.js)
js/98-guia-maikon.js  ← 🧭 Guia das ferramentas do Maikon — o MESMO texto em todos os apps (Mi (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/lib/guia-maikon.js)
js/98-montar.js       ← Monta ferramentas/*.js do Caça-Bug a partir dos HTML originais (sem me (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/montar.py)
js/98-perito.js       ← Ferramenta do Caça-Bug — gerada a partir do HTML original (não edite a (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/perito.js)
js/98-projeto-lab.js  ← Ferramenta do Caça-Bug — gerada a partir do HTML original (não edite a (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/projeto-lab.js)
js/98-triagem.js      ← Ferramenta do Caça-Bug — gerada a partir do HTML original (não edite a (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/triagem.js)
js/98-zip.js          ← Caça-Bug — 20-zip.js (o mesmo do Mini SK) Lê e cria arquivos .zip SEM  (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/js/20-zip.js)
js/98-projeto.js      ← Caça-Bug — 30-projeto.js Projetos: importar (.zip, arquivos soltos ou  (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/js/30-projeto.js)
js/98-ferramentas.js  ← Caça-Bug — 40-ferramentas.js Abre cada ferramenta (Cirurgião, Projeto  (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/js/40-ferramentas.js)
js/98-organizar.js    ← Caça-Bug — 45-organizar.js Aba 🗂️ Organizar: pega o projeto em uso (a (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/js/45-organizar.js)
js/98-relatorios.js   ← Caça-Bug — 50-relatorios.js 📋 Relatórios guardados: cada análise fica (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/js/50-relatorios.js)
js/98-comparar.js     ← Caça-Bug — 60-comparar.js ⚖️ Comparar versões: escolha 2 ou mais proje (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/js/60-comparar.js)
js/98-ia.js           ← Caça-Bug — 70-ia.js · 🤖 IA O MEU CHAT aqui dentro: as suas chaves (Ge (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/js/70-ia.js)
js/98-expo-core.js    ← expo-core.js — ☁️ Consertar um projeto EXPO para gerar APK pelo EAS Us (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/js/lib/expo-core.js)
js/98-organizar-core.js← logica (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/js/lib/organizar-core.js)
js/98-plano-core.js   ← logica (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/js/lib/plano-core.js)
js/98-ia.js           ← Assistente Jurídico — 10-ia.js Fala com a IA. Principal: Google Gemini (era client/public/ferramentas/mini-juridico/js/10-ia.js)
js/98-voz.js          ← Assistente Jurídico — 12-voz.js 🎤 Ditado (falar e virar texto) e 🔊 l (era client/public/ferramentas/mini-juridico/js/12-voz.js)
js/98-importar.js     ← Assistente Jurídico — 15-importar.js Lê arquivos: PDF, Word (.docx), T (era client/public/ferramentas/mini-juridico/js/15-importar.js)
js/98-internet.js     ← Assistente Jurídico — 16-internet.js 🌐 Pesquisa na internet para QUAL (era client/public/ferramentas/mini-juridico/js/16-internet.js)
js/98-texto.js        ← Assistente Jurídico — 18-texto.js Transforma o texto que a IA devolve  (era client/public/ferramentas/mini-juridico/js/18-texto.js)
js/98-processar.js    ← Assistente Jurídico — 20-processar.js ⚡ Processar: cole/abra o texto d (era client/public/ferramentas/mini-juridico/js/20-processar.js)
js/98-drive.js        ← Assistente Jurídico — 22-drive.js ☁️ GOOGLE DRIVE DIRETO: manda e busc (era client/public/ferramentas/mini-juridico/js/22-drive.js)
js/98-regras.js       ← Assistente Jurídico — 25-regras.js 📜 O "cérebro" do seu escritório, q (era client/public/ferramentas/mini-juridico/js/25-regras.js)
js/98-editor.js       ← Assistente Jurídico — 30-editor.js ✏️ Editor com formatação de verdade (era client/public/ferramentas/mini-juridico/js/30-editor.js)
js/98-docx.js         ← Assistente Jurídico — 35-docx.js ⬇ Word de VERDADE (.docx), feito aqui (era client/public/ferramentas/mini-juridico/js/35-docx.js)
js/98-conversa.js     ← Assistente Jurídico — 40-conversa.js 💬 Conversa com a IA sobre o caso (era client/public/ferramentas/mini-juridico/js/40-conversa.js)
js/98-documentos.js   ← Assistente Jurídico — 50-documentos.js 📁 Documentos salvos no aparelh (era client/public/ferramentas/mini-juridico/js/50-documentos.js)
js/98-biblioteca.js   ← Assistente Jurídico — 55-biblioteca.js 📐 Modelos (peças prontas com [ (era client/public/ferramentas/mini-juridico/js/55-biblioteca.js)
js/98-codigos.js      ← Assistente Jurídico — 60-codigos.js 🧪 MEUS CÓDIGOS: playground que GU (era client/public/ferramentas/mini-juridico/js/60-codigos.js)
js/98-ferramentas.js  ← Assistente Jurídico — 70-ferramentas.js 🧰 As ferramentas que já funci (era client/public/ferramentas/mini-juridico/js/70-ferramentas.js)
js/98-config.js       ← Assistente Jurídico — 80-config.js ⚙️ Chave da IA (Gemini grátis + Gro (era client/public/ferramentas/mini-juridico/js/80-config.js)
js/98-voz-francisco.js← !/usr/bin/env python3 -*- coding: utf-8 -*- (era client/public/ferramentas/mini-juridico/kits/voz-francisco.py)
js/98-plano-b.js      ← 🧩 PLANO B do SK Jurídico (28/10) — feito pelo Mini SK / Claude. Quand (era client/public/plano-b.js)
js/98-use-mobile.js   ← logica (era client/src/hooks/use-mobile.tsx)
js/98-use-toast.js    ← logica (era client/src/hooks/use-toast.ts)
js/98-chaves.js       ← 🔑 Chave própria: reconhece QUALQUER chave pelo começo dela (prefixo). (era client/src/lib/chaves.ts)
js/98-legal-formatter.js← Converts AI-generated plain text (legal documents) to properly formatt (era client/src/lib/legal-formatter.ts)
js/98-queryclient.js  ← logica (era client/src/lib/queryClient.ts)
js/98-sync-storage.js ← SyncStorage — Persistência local robusta Usa IndexedDB como armazename (era client/src/lib/sync-storage.ts)
js/98-utils.js        ← logica (era client/src/lib/utils.ts)
js/98-app.js          ← tela (era client/src/App.tsx)
js/98-drizzle-config.js← Cria as tabelas no seu banco (Neon ou Supabase): coloque o endereço em (era drizzle.config.ts)
js/98-antigo-preload.js← SK Jurídico — Preload Electron Expõe APIs seguras para o renderer via  (era electron/antigo-preload.js)
js/98-main-antigo-1-7-0.js← SK Jurídico IA — Electron Main Process Versão: 1.7.0 Inicia o backend  (era electron/main-antigo-1.7.0.js)
js/98-voz.js          ← 🗣 voz.cjs — a voz Francisco GRÁTIS, já DENTRO do programa do PC (não  (era electron/voz.cjs)
js/98-permissoes-android.js← 🔓 Coloca o KIT COMPLETO de autorizações no APK (o GitHub roda isto an (era ferramentas/permissoes-android.cjs)
js/98-voltar-android.js← ⬅ Botão VOLTAR do celular dentro do APK: volta a página DENTRO do app  (era ferramentas/voltar-android.cjs)
js/98-iniciar.js      ← ⚖️ npm run dev — liga o SK Jurídico inteiro com UM comando: o SERVIDOR (era iniciar.mjs)
js/98-modelos-ia.js   ← 🤖 Nomes dos modelos de IA num lugar só (15/11). Quando o Google ou a  (era shared/modelos-ia.ts)
js/98-vite-config.js  ← ⚖️ SK Jurídico 1.7.1 (versão simplificada) — a TELA. npm run tela   →  (era vite.config.ts)
js/98-cacador-erros.js← 🐞 Caçador de erros — lado do SERVIDOR (só observa; não muda o funcion (era server/cacador-erros.ts)
js/98-file-storage.js ← SK Jurídico — FileStorage: armazenamento local em arquivo JSON Ativado (era server/file-storage.ts)
js/98-gemini-ponte.js ← Ponte do Gemini — chave nova "AQ." (e a antiga "AIza"). O Google troco (era server/gemini-ponte.ts)
js/98-gemini-reserva.js← 🛟 Reserva do Gemini (15/11): se o Google tirar um modelo do ar (erro  (era server/gemini-reserva.ts)
js/98-logger.js       ← servidor (era server/lib/logger.ts)
js/98-server.js       ← servidor (era server/index.ts)
js/98-local-config.js ← servidor (era server/local-config.ts)
js/98-jwt-auth.js     ← servidor (era server/middleware/jwt-auth.ts)
js/98-ai.js           ← servidor (era server/routes/ai.ts)
js/98-assinatura.js   ← Assinatura Digital — BirdID + VIDaaS + A1/A3 (ITI) BirdID é uma plataf (era server/routes/assinatura.ts)
js/98-auth-jwt.js     ← Auth JWT — Autenticação multi-usuário com JWT POST /api/auth/escritori (era server/routes/auth-jwt.ts)
js/98-colaborativo.js ← SK Jurídico v1.6.0 — Modo Colaborativo (SSE + REST) Permite que múltip (era server/routes/colaborativo.ts)
js/98-compat.js       ← 🔧 compat.ts — rotas que a TELA do 1.7 chama e que o servidor do 1.7 n (era server/routes/compat.ts)
js/98-crud.js         ← servidor (era server/routes/crud.ts)
js/98-drive-sync.js   ← Google Drive Sync — Sincronização completa de documentos POST /api/dri (era server/routes/drive-sync.ts)
js/98-extra.js        ← Extra routes migrated from ZIP2/routes.ts Covers: JWT, DataJud queries (era server/routes/extra.ts)
js/98-health.js       ← servidor (era server/routes/health.ts)
js/98-routes.js       ← servidor (era server/routes/index.ts)
js/98-integracoes.js  ← Integrações com sistemas jurídicos externos: e-SAJ, PROJUDI, SEEU, Epr (era server/routes/integracoes.ts)
js/98-jurisprudencia.js← servidor (era server/routes/jurisprudencia.ts)
js/98-ollama.js       ← 🦙 Ollama — IA grátis rodando no PRÓPRIO computador (ou no Termux do c (era server/routes/ollama.ts)
js/98-pje.js          ← PJe — Processo Judicial Eletrônico Consulta de processos via API públi (era server/routes/pje.ts)
js/98-prazos.js       ← Prazos processuais + Push Notifications FCM GET    /api/prazos         (era server/routes/prazos.ts)
js/98-settings.js     ← servidor (era server/routes/settings.ts)
js/98-status.js       ← Status e Health Check Estendido GET /api/status           — Status com (era server/routes/status.ts)
js/98-upload.js       ← servidor (era server/routes/upload.ts)
js/98-storage.js      ← servidor (era server/storage.ts)
js/98-client.js       ← SK Jurídico — Assistente IA (era client/index.html)
js/98-calculadora-sentenca.js← Calculadora da Sentença — Memória de cálculo (era client/public/ferramentas/calculadora-sentenca.html)
js/98-colador.js      ← Colador de Links — 🔗 Colador de Links (era client/public/ferramentas/colador.html)
js/98-meu-chat.js     ← Meu Chat (era client/public/ferramentas/meu-chat/index.html)
js/98-meu-chat.js     ← Meu Chat (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/index.html)
js/98-cacabug.js      ← Caça-Bug (era client/public/ferramentas/mini-juridico/ferramentas/cacabug/index.html)
js/98-calculadora-sentenca.js← Calculadora da Sentença — Memória de cálculo (era client/public/ferramentas/mini-juridico/ferramentas/calculadora-sentenca.html)
js/98-colador.js      ← Colador de Links — 🔗 Colador de Links (era client/public/ferramentas/mini-juridico/ferramentas/colador.html)
js/98-colecionador.js ← Colecionador de Comandos (era client/public/ferramentas/mini-juridico/ferramentas/colecionador.html)
js/98-comparador.js   ← Comparador de Versões — ⚖️ Comparador de Versões (era client/public/ferramentas/mini-juridico/ferramentas/comparador.html)
js/98-comunicacoes.js ← Comunicações Processuais — ⚖️ Comunicações Processuais (era client/public/ferramentas/mini-juridico/ferramentas/comunicacoes.html)
js/98-extrator.js     ← Extrator de Sites — 🛠️ Extrator de Sites (era client/public/ferramentas/mini-juridico/ferramentas/extrator.html)
js/98-juntador.js     ← Juntador de Arquivos — 🧩 Juntador de Arquivos (era client/public/ferramentas/mini-juridico/ferramentas/juntador.html)
js/98-laboratorio.js  ← Laboratório HTML — Advocacia Previdenciária (era client/public/ferramentas/mini-juridico/ferramentas/laboratorio.html)
js/98-limpador.js     ← Limpador de Processos — Limpador de Processos (era client/public/ferramentas/mini-juridico/ferramentas/limpador.html)
js/98-organizador.js  ← Organizador de Documentos — 📑 Organizador de Documentos (era client/public/ferramentas/mini-juridico/ferramentas/organizador.html)
js/98-perito.js       ← Perito de Metadados — Perito de Metadados (era client/public/ferramentas/mini-juridico/ferramentas/perito.html)
js/98-verificador-citacoes.js← Verificador de Citações (era client/public/ferramentas/mini-juridico/ferramentas/verificador-citacoes.html)
js/98-mini-juridico.js← Assistente Jurídico (era client/public/ferramentas/mini-juridico/index.html)
js/98-montador-universal.js← Montador Universal — 🧩 Montador Universal (era client/public/ferramentas/montador-universal.html)
js/98-verificador-citacoes.js← Verificador de Citações (era client/public/ferramentas/verificador-citacoes.html)
js/98-ollama.js       ← 🦙 Ollama — SK Jurídico — 🦙 Ollama — IA grátis no seu aparelho (era client/public/ollama.html)
js/98-chave-ajuda.js  ← tela (era client/src/components/chave-ajuda.tsx)
js/98-ollama-card.js  ← 🦙 Ollama — IA grátis no próprio computador (ou no Termux do celular), (era client/src/components/ollama-card.tsx)
js/98-pwa-install.js  ← tela (era client/src/components/pwa-install.tsx)
js/98-theme-provider.js← tela (era client/src/components/theme-provider.tsx)
js/98-theme-toggle.js ← tela (era client/src/components/theme-toggle.tsx)
js/98-tiptap-editor.js← tela (era client/src/components/tiptap-editor.tsx)
js/98-accordion.js    ← tela (era client/src/components/ui/accordion.tsx)
js/98-alert-dialog.js ← tela (era client/src/components/ui/alert-dialog.tsx)
js/98-alert.js        ← tela (era client/src/components/ui/alert.tsx)
js/98-aspect-ratio.js ← tela (era client/src/components/ui/aspect-ratio.tsx)
js/98-avatar.js       ← tela (era client/src/components/ui/avatar.tsx)
js/98-badge.js        ← tela (era client/src/components/ui/badge.tsx)
js/98-breadcrumb.js   ← tela (era client/src/components/ui/breadcrumb.tsx)
js/98-button-group.js ← tela (era client/src/components/ui/button-group.tsx)
js/98-button.js       ← tela (era client/src/components/ui/button.tsx)
js/98-calendar.js     ← tela (era client/src/components/ui/calendar.tsx)
js/98-card.js         ← tela (era client/src/components/ui/card.tsx)
js/98-carousel.js     ← tela (era client/src/components/ui/carousel.tsx)
js/98-chart.js        ← tela (era client/src/components/ui/chart.tsx)
js/98-checkbox.js     ← tela (era client/src/components/ui/checkbox.tsx)
js/98-collapsible.js  ← tela (era client/src/components/ui/collapsible.tsx)
js/98-command.js      ← tela (era client/src/components/ui/command.tsx)
js/98-context-menu.js ← tela (era client/src/components/ui/context-menu.tsx)
js/98-dialog.js       ← tela (era client/src/components/ui/dialog.tsx)
js/98-drawer.js       ← tela (era client/src/components/ui/drawer.tsx)
js/98-dropdown-menu.js← tela (era client/src/components/ui/dropdown-menu.tsx)
js/98-empty.js        ← tela (era client/src/components/ui/empty.tsx)
js/98-field.js        ← tela (era client/src/components/ui/field.tsx)
js/98-form.js         ← tela (era client/src/components/ui/form.tsx)
js/98-hover-card.js   ← tela (era client/src/components/ui/hover-card.tsx)
js/98-input-group.js  ← tela (era client/src/components/ui/input-group.tsx)
js/98-input-otp.js    ← tela (era client/src/components/ui/input-otp.tsx)
js/98-input.js        ← tela (era client/src/components/ui/input.tsx)
js/98-item.js         ← tela (era client/src/components/ui/item.tsx)
js/98-kbd.js          ← tela (era client/src/components/ui/kbd.tsx)
js/98-label.js        ← tela (era client/src/components/ui/label.tsx)
js/98-menubar.js      ← tela (era client/src/components/ui/menubar.tsx)
js/98-navigation-menu.js← tela (era client/src/components/ui/navigation-menu.tsx)
js/98-pagination.js   ← tela (era client/src/components/ui/pagination.tsx)
js/98-popover.js      ← tela (era client/src/components/ui/popover.tsx)
js/98-progress.js     ← tela (era client/src/components/ui/progress.tsx)
js/98-radio-group.js  ← tela (era client/src/components/ui/radio-group.tsx)
js/98-resizable.js    ← tela (era client/src/components/ui/resizable.tsx)
js/98-scroll-area.js  ← tela (era client/src/components/ui/scroll-area.tsx)
js/98-select.js       ← tela (era client/src/components/ui/select.tsx)
js/98-separator.js    ← tela (era client/src/components/ui/separator.tsx)
js/98-sheet.js        ← tela (era client/src/components/ui/sheet.tsx)
js/98-sidebar.js      ← tela (era client/src/components/ui/sidebar.tsx)
js/98-skeleton.js     ← tela (era client/src/components/ui/skeleton.tsx)
js/98-slider.js       ← tela (era client/src/components/ui/slider.tsx)
js/98-sonner.js       ← tela (era client/src/components/ui/sonner.tsx)
js/98-spinner.js      ← tela (era client/src/components/ui/spinner.tsx)
js/98-switch.js       ← tela (era client/src/components/ui/switch.tsx)
js/98-table.js        ← tela (era client/src/components/ui/table.tsx)
js/98-tabs.js         ← tela (era client/src/components/ui/tabs.tsx)
js/98-textarea.js     ← tela (era client/src/components/ui/textarea.tsx)
js/98-toast.js        ← tela (era client/src/components/ui/toast.tsx)
js/98-toaster.js      ← tela (era client/src/components/ui/toaster.tsx)
js/98-toggle-group.js ← tela (era client/src/components/ui/toggle-group.tsx)
js/98-toggle.js       ← tela (era client/src/components/ui/toggle.tsx)
js/98-tooltip.js      ← tela (era client/src/components/ui/tooltip.tsx)
js/98-admin.js        ← tela (era client/src/pages/admin.tsx)
js/98-assinatura.js   ← tela (era client/src/pages/assinatura.tsx)
js/98-auditoria-financeira.js← tela (era client/src/pages/auditoria-financeira.tsx)
js/98-codigo.js       ← tela (era client/src/pages/codigo.tsx)
js/98-colaborativo.js ← SK Jurídico v1.6.0 — Modo Colaborativo Múltiplos advogados editam o me (era client/src/pages/colaborativo.tsx)
js/98-comparador-juridico.js← tela (era client/src/pages/comparador-juridico.tsx)
js/98-comunicacoes-cnj.js← tela (era client/src/pages/comunicacoes-cnj.tsx)
js/98-configuracoes.js← tela (era client/src/pages/configuracoes.tsx)
js/98-consulta-corporativo.js← tela (era client/src/pages/consulta-corporativo.tsx)
js/98-consulta-pdpj.js← tela (era client/src/pages/consulta-pdpj.tsx)
js/98-consulta-processual.js← tela (era client/src/pages/consulta-processual.tsx)
js/98-ementas.js      ← tela (era client/src/pages/ementas.tsx)
js/98-escritorio.js   ← tela (era client/src/pages/escritorio.tsx)
js/98-ferramentas.js  ← tela (era client/src/pages/ferramentas.tsx)
js/98-filtrador.js    ← tela (era client/src/pages/filtrador.tsx)
js/98-historico.js    ← tela (era client/src/pages/historico.tsx)
js/98-jurisprudencia.js← tela (era client/src/pages/jurisprudencia.tsx)
js/98-legal-assistant.js← tela (era client/src/pages/legal-assistant.tsx)
js/98-login.js        ← tela (era client/src/pages/login.tsx)
js/98-not-found.js    ← tela (era client/src/pages/not-found.tsx)
js/98-painel-processos.js← tela (era client/src/pages/painel-processos.tsx)
js/98-pje.js          ← tela (era client/src/pages/pje.tsx)
js/98-playground.js   ← tela (era client/src/pages/playground.tsx)
js/98-prazos.js       ← tela (era client/src/pages/prazos.tsx)
js/98-previdenciario.js← tela (era client/src/pages/previdenciario.tsx)
js/98-robo-djen.js    ← tela (era client/src/pages/robo-djen.tsx)
js/98-status.js       ← tela (era client/src/pages/status.tsx)
js/98-templates-juridicos.js← tela (era client/src/pages/templates-juridicos.tsx)
js/98-token-generator.js← tela (era client/src/pages/token-generator.tsx)
js/98-tramitacao.js   ← tela (era client/src/pages/tramitacao.tsx)
js/99-app.js          ← o último: monta a tela com o que embarcou
```

## 3. As partes, uma por uma

| # | Era | Vira | Tipo | O que faz | Usa |
|---|---|---|---|---|---|
| 1 | `shared/schema.ts` | `js/10-schema.js` | dados | — | — |
| 2 | `shared/db.ts` | `js/15-db.js` | dados | — | schema.ts |
| 3 | `build-server.mjs` | `js/20-build-server.js` | logica | buildAll | — |
| 4 | `capacitor.config.ts` | `js/25-capacitor-config.js` | logica | — | — |
| 5 | `client/public/cacador-erros.js` | `js/30-cacador-erros.js` | logica | 🐞 CAÇADOR DE ERROS — só observa, não muda nada no Jurídico. Anota sozinho: - erros da pág | — |
| 6 | `client/public/ferramentas/meu-chat/js/00-base.js` | `js/35-base.js` | logica | Meu Chat — 00-base.js: peças comuns (MC) | — |
| 7 | `client/public/ferramentas/meu-chat/js/10-banco.js` | `js/40-banco.js` | logica | Meu Chat — 10-banco.js: onde tudo fica guardado (IndexedDB do aparelho — não some ao fecha | — |
| 8 | `client/public/ferramentas/meu-chat/js/20-provedores.js` | `js/45-provedores.js` | logica | Meu Chat — 20-provedores.js: conversar com as IAs (Gemini, Groq, OpenRouter, OpenAI, DeepS | — |
| 9 | `client/public/ferramentas/meu-chat/js/30-memoria.js` | `js/50-memoria.js` | logica | Meu Chat — 30-memoria.js: 🧠 a memória que vai junto em TODA conversa. A IA guarda sozinha | — |
| 10 | `client/public/ferramentas/meu-chat/js/33-contextos.js` | `js/55-contextos.js` | logica | Meu Chat — 33-contextos.js: 📌 CONTEXTOS — "cartões" de assunto que você LIGA e DESLIGA. D | — |
| 11 | `client/public/ferramentas/meu-chat/js/35-jeito.js` | `js/60-jeito.js` | logica | Meu Chat — 35-jeito.js: 🎭 O JEITO DE CADA IA. Para não ter "mudança drástica" quando troc | — |
| 12 | `client/public/ferramentas/meu-chat/js/40-voz.js` | `js/65-voz.js` | logica | Meu Chat — 40-voz.js: 🎤 falar (ditado) e 🔊 ouvir a resposta. 🔊 DOIS "motores" de voz (⚙ | — |
| 13 | `client/public/ferramentas/meu-chat/js/50-internet.js` | `js/70-internet.js` | logica | Meu Chat — 50-internet.js: 🌐 pesquisar e 🔗 ler links. - Gemini e Claude pesquisam sozinh | — |
| 14 | `client/public/ferramentas/meu-chat/js/60-previa.js` | `js/75-previa.js` | logica | Meu Chat — 60-previa.js: 👁 ver o código funcionando, na hora. - HTML: abre a página como  | — |
| 15 | `client/public/ferramentas/meu-chat/js/70-texto.js` | `js/80-texto.js` | logica | Meu Chat — 70-texto.js: mostra a resposta da IA bonitinha (negrito, listas, links, blocos  | — |
| 16 | `client/public/ferramentas/meu-chat/js/80-chat.js` | `js/85-chat.js` | logica | Meu Chat — 80-chat.js: a conversa (mensagens, fotos, mandar, parar, lista de conversas). C | — |
| 17 | `client/public/ferramentas/meu-chat/js/85-config.js` | `js/90-config.js` | logica | Meu Chat — 85-config.js: ⚙️ chaves das IAs, modelo, busca, voz, instruções, tema | — |
| 18 | `client/public/ferramentas/meu-chat/js/87-cofre.js` | `js/91-cofre.js` | logica | Meu Chat — 87-cofre.js: 🔐 Cofre de chaves. Mostra cada chave guardada (👁 ver, 📋 copiar) | — |
| 19 | `client/public/ferramentas/meu-chat/js/90-backup.js` | `js/92-backup.js` | logica | Meu Chat — 90-backup.js: 💾 backup de tudo (conversas + memória + ajustes) e restaurar SEM | — |
| 20 | `client/public/ferramentas/meu-chat/js/95-ponte-lab.js` | `js/93-ponte-lab.js` | logica | 🔬 Ponte com o Laboratório: quando o Meu Chat está DENTRO do Laboratório (aba 🤖 IA), o La | — |
| 21 | `client/public/ferramentas/meu-chat/js/99-app.js` | css/app.css | logica | Meu Chat — 99-app.js: liga tudo quando abre | — |
| 22 | `client/public/ferramentas/meu-chat/js/lib/cofre-arquivo.js` | `js/94-cofre-arquivo.js` | logica | 🔐 Arquivo de chaves do Maikon — o MESMO formato no Mini SK, no Meu Chat e no que vier dep | — |
| 23 | `client/public/ferramentas/meu-chat/js/lib/guia-maikon.js` | `js/95-guia-maikon.js` | logica | 🧭 Guia das ferramentas do Maikon — o MESMO texto em todos os apps (Mini SK, Meu Chat…). A | — |
| 24 | `client/public/ferramentas/meu-chat/voz-francisco.py` | `js/96-voz-francisco.js` | logica | !/usr/bin/env python3 -*- coding: utf-8 -*- | — |
| 25 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/ai-code-studio.js` | `js/97-ai-code-studio.js` | logica | Ferramenta do Caça-Bug — gerada a partir do HTML original (não edite aqui; edite o origina | — |
| 26 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/analisador-universal.js` | `js/98-analisador-universal.js` | logica | Ferramenta do Caça-Bug — gerada a partir do HTML original (não edite aqui; edite o origina | — |
| 27 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/cirurgiao.js` | `js/98-cirurgiao.js` | logica | Ferramenta do Caça-Bug — gerada a partir do HTML original (não edite aqui; edite o origina | — |
| 28 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/gerador-eas.js` | `js/98-gerador-eas.js` | logica | Ferramenta do Caça-Bug — gerada a partir do HTML original (não edite aqui; edite o origina | — |
| 29 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/limpador.js` | `js/98-limpador.js` | logica | Ferramenta do Caça-Bug — gerada a partir do HTML original (não edite aqui; edite o origina | — |
| 30 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/00-base.js` | `js/98-base.js` | logica | Meu Chat — 00-base.js: peças comuns (MC) | — |
| 31 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/10-banco.js` | `js/98-banco.js` | logica | Meu Chat — 10-banco.js: onde tudo fica guardado (IndexedDB do aparelho — não some ao fecha | — |
| 32 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/20-provedores.js` | `js/98-provedores.js` | logica | Meu Chat — 20-provedores.js: conversar com as IAs (Gemini, Groq, OpenRouter, OpenAI, DeepS | — |
| 33 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/30-memoria.js` | `js/98-memoria.js` | logica | Meu Chat — 30-memoria.js: 🧠 a memória que vai junto em TODA conversa. A IA guarda sozinha | — |
| 34 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/40-voz.js` | `js/98-voz.js` | logica | Meu Chat — 40-voz.js: 🎤 falar (ditado) e 🔊 ouvir a resposta. 🔊 DOIS "motores" de voz (⚙ | — |
| 35 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/50-internet.js` | `js/98-internet.js` | logica | Meu Chat — 50-internet.js: 🌐 pesquisar e 🔗 ler links. - Gemini e Claude pesquisam sozinh | — |
| 36 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/60-previa.js` | `js/98-previa.js` | logica | Meu Chat — 60-previa.js: 👁 ver o código funcionando, na hora. - HTML: abre a página como  | — |
| 37 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/70-texto.js` | `js/98-texto.js` | logica | Meu Chat — 70-texto.js: mostra a resposta da IA bonitinha (negrito, listas, links, blocos  | — |
| 38 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/80-chat.js` | `js/98-chat.js` | logica | Meu Chat — 80-chat.js: a conversa (mensagens, fotos, mandar, parar, lista de conversas). C | — |
| 39 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/85-config.js` | `js/98-config.js` | logica | Meu Chat — 85-config.js: ⚙️ chaves das IAs, modelo, busca, voz, instruções, tema | — |
| 40 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/87-cofre.js` | `js/98-cofre.js` | logica | Meu Chat — 87-cofre.js: 🔐 Cofre de chaves. Mostra cada chave guardada (👁 ver, 📋 copiar) | — |
| 41 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/90-backup.js` | `js/98-backup.js` | logica | Meu Chat — 90-backup.js: 💾 backup de tudo (conversas + memória + ajustes) e restaurar SEM | — |
| 42 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/95-ponte-lab.js` | `js/98-ponte-lab.js` | logica | 🔬 Ponte com o Laboratório: quando o Meu Chat está DENTRO do Laboratório (aba 🤖 IA), o La | — |
| 43 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/99-app.js` | css/app.css | logica | Meu Chat — 99-app.js: liga tudo quando abre | — |
| 44 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/lib/cofre-arquivo.js` | `js/98-cofre-arquivo.js` | logica | 🔐 Arquivo de chaves do Maikon — o MESMO formato no Mini SK, no Meu Chat e no que vier dep | — |
| 45 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/lib/guia-maikon.js` | `js/98-guia-maikon.js` | logica | 🧭 Guia das ferramentas do Maikon — o MESMO texto em todos os apps (Mini SK, Meu Chat…). A | — |
| 46 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/montar.py` | `js/98-montar.js` | logica | Monta ferramentas/*.js do Caça-Bug a partir dos HTML originais (sem mexer neles). Uso: pyt | — |
| 47 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/perito.js` | `js/98-perito.js` | logica | Ferramenta do Caça-Bug — gerada a partir do HTML original (não edite aqui; edite o origina | — |
| 48 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/projeto-lab.js` | `js/98-projeto-lab.js` | logica | Ferramenta do Caça-Bug — gerada a partir do HTML original (não edite aqui; edite o origina | — |
| 49 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/triagem.js` | `js/98-triagem.js` | logica | Ferramenta do Caça-Bug — gerada a partir do HTML original (não edite aqui; edite o origina | — |
| 50 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/js/00-core.js` | css/app.css | logica | Caça-Bug — 00-core.js (a mesma base do Mini SK, com banco próprio) Base de tudo: atalhos,  | — |
| 51 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/js/20-zip.js` | `js/98-zip.js` | logica | Caça-Bug — 20-zip.js (o mesmo do Mini SK) Lê e cria arquivos .zip SEM biblioteca externa ( | — |
| 52 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/js/30-projeto.js` | `js/98-projeto.js` | logica | Caça-Bug — 30-projeto.js Projetos: importar (.zip, arquivos soltos ou pasta), guardar no a | — |
| 53 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/js/40-ferramentas.js` | `js/98-ferramentas.js` | logica | Caça-Bug — 40-ferramentas.js Abre cada ferramenta (Cirurgião, Projeto Lab, Triagem, Perito | — |
| 54 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/js/45-organizar.js` | `js/98-organizar.js` | logica | Caça-Bug — 45-organizar.js Aba 🗂️ Organizar: pega o projeto em uso (aquela pasta "embolad | — |
| 55 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/js/50-relatorios.js` | `js/98-relatorios.js` | logica | Caça-Bug — 50-relatorios.js 📋 Relatórios guardados: cada análise fica salva no aparelho,  | — |
| 56 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/js/60-comparar.js` | `js/98-comparar.js` | logica | Caça-Bug — 60-comparar.js ⚖️ Comparar versões: escolha 2 ou mais projetos guardados e veja | — |
| 57 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/js/70-ia.js` | `js/98-ia.js` | logica | Caça-Bug — 70-ia.js · 🤖 IA O MEU CHAT aqui dentro: as suas chaves (Gemini, Groq, OpenRout | — |
| 58 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/js/99-app.js` | css/app.css | logica | Caça-Bug — 99-app.js Liga tudo: abas de baixo, tela de Projetos e tela de Diagnóstico | — |
| 59 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/js/lib/expo-core.js` | `js/98-expo-core.js` | logica | expo-core.js — ☁️ Consertar um projeto EXPO para gerar APK pelo EAS Usado pelo Caça-Bug (D | app.json |
| 60 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/js/lib/organizar-core.js` | `js/98-organizar-core.js` | logica | base, dir, ext, norm | — |
| 61 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/js/lib/plano-core.js` | `js/98-plano-core.js` | logica | ext, uniq, normRota, arvore | — |
| 62 | `client/public/ferramentas/mini-juridico/js/00-core.js` | css/app.css | logica | Assistente Jurídico — 00-core.js  (A LOCOMOTIVA: vem primeiro) Cria o "caixa comum" J que  | — |
| 63 | `client/public/ferramentas/mini-juridico/js/10-ia.js` | `js/98-ia.js` | logica | Assistente Jurídico — 10-ia.js Fala com a IA. Principal: Google Gemini (chave grátis, AIza | — |
| 64 | `client/public/ferramentas/mini-juridico/js/12-voz.js` | `js/98-voz.js` | logica | Assistente Jurídico — 12-voz.js 🎤 Ditado (falar e virar texto) e 🔊 leitura em voz NATURA | — |
| 65 | `client/public/ferramentas/mini-juridico/js/15-importar.js` | `js/98-importar.js` | logica | Assistente Jurídico — 15-importar.js Lê arquivos: PDF, Word (.docx), TXT, MD, RTF, HTML. P | — |
| 66 | `client/public/ferramentas/mini-juridico/js/16-internet.js` | `js/98-internet.js` | logica | Assistente Jurídico — 16-internet.js 🌐 Pesquisa na internet para QUALQUER IA (Ollama, Gro | — |
| 67 | `client/public/ferramentas/mini-juridico/js/18-texto.js` | `js/98-texto.js` | logica | Assistente Jurídico — 18-texto.js Transforma o texto que a IA devolve (com ##, **negrito** | — |
| 68 | `client/public/ferramentas/mini-juridico/js/20-processar.js` | `js/98-processar.js` | logica | Assistente Jurídico — 20-processar.js ⚡ Processar: cole/abra o texto do processo → escolha | — |
| 69 | `client/public/ferramentas/mini-juridico/js/22-drive.js` | `js/98-drive.js` | logica | Assistente Jurídico — 22-drive.js ☁️ GOOGLE DRIVE DIRETO: manda e busca arquivos na SUA co | — |
| 70 | `client/public/ferramentas/mini-juridico/js/25-regras.js` | `js/98-regras.js` | logica | Assistente Jurídico — 25-regras.js 📜 O "cérebro" do seu escritório, que cresce com o temp | — |
| 71 | `client/public/ferramentas/mini-juridico/js/30-editor.js` | `js/98-editor.js` | logica | Assistente Jurídico — 30-editor.js ✏️ Editor com formatação de verdade (folha A4, padrão A | — |
| 72 | `client/public/ferramentas/mini-juridico/js/35-docx.js` | `js/98-docx.js` | logica | Assistente Jurídico — 35-docx.js ⬇ Word de VERDADE (.docx), feito aqui no aparelho, sem in | — |
| 73 | `client/public/ferramentas/mini-juridico/js/40-conversa.js` | `js/98-conversa.js` | logica | Assistente Jurídico — 40-conversa.js 💬 Conversa com a IA sobre o caso — por texto ou por  | — |
| 74 | `client/public/ferramentas/mini-juridico/js/50-documentos.js` | `js/98-documentos.js` | logica | Assistente Jurídico — 50-documentos.js 📁 Documentos salvos no aparelho + 🕐 histórico do  | — |
| 75 | `client/public/ferramentas/mini-juridico/js/55-biblioteca.js` | `js/98-biblioteca.js` | logica | Assistente Jurídico — 55-biblioteca.js 📐 Modelos (peças prontas com [CAMPOS]) e 📚 Ementa | — |
| 76 | `client/public/ferramentas/mini-juridico/js/60-codigos.js` | `js/98-codigos.js` | logica | Assistente Jurídico — 60-codigos.js 🧪 MEUS CÓDIGOS: playground que GUARDA. Para os seus c | — |
| 77 | `client/public/ferramentas/mini-juridico/js/70-ferramentas.js` | `js/98-ferramentas.js` | logica | Assistente Jurídico — 70-ferramentas.js 🧰 As ferramentas que já funcionam, cada uma no se | — |
| 78 | `client/public/ferramentas/mini-juridico/js/80-config.js` | `js/98-config.js` | logica | Assistente Jurídico — 80-config.js ⚙️ Chave da IA (Gemini grátis + Groq de reserva), voz,  | — |
| 79 | `client/public/ferramentas/mini-juridico/js/99-app.js` | css/app.css | logica | Assistente Jurídico — 99-app.js  (O ÚLTIMO VAGÃO: vem por último) Monta cada módulo na sua | — |
| 80 | `client/public/ferramentas/mini-juridico/kits/voz-francisco.py` | `js/98-voz-francisco.js` | logica | !/usr/bin/env python3 -*- coding: utf-8 -*- | — |
| 81 | `client/public/plano-b.js` | `js/98-plano-b.js` | logica | 🧩 PLANO B do SK Jurídico (28/10) — feito pelo Mini SK / Claude. Quando o SERVIDOR do jurí | plano-b.js |
| 82 | `client/src/hooks/use-mobile.tsx` | `js/98-use-mobile.js` | logica | useIsMobile, onChange | — |
| 83 | `client/src/hooks/use-toast.ts` | `js/98-use-toast.js` | logica | genId, addToRemoveQueue, dispatch, toast | toast |
| 84 | `client/src/lib/chaves.ts` | `js/98-chaves.js` | logica | 🔑 Chave própria: reconhece QUALQUER chave pelo começo dela (prefixo). Se um dia mudarem o | — |
| 85 | `client/src/lib/legal-formatter.ts` | `js/98-legal-formatter.js` | logica | Converts AI-generated plain text (legal documents) to properly formatted HTML following AB | — |
| 86 | `client/src/lib/queryClient.ts` | `js/98-queryclient.js` | logica | resolveUrl, buscar, throwIfResNotOk, apiRequest | — |
| 87 | `client/src/lib/sync-storage.ts` | `js/98-sync-storage.js` | logica | SyncStorage — Persistência local robusta Usa IndexedDB como armazenamento primário e local | — |
| 88 | `client/src/lib/utils.ts` | `js/98-utils.js` | logica | — | — |
| 89 | `client/src/App.tsx` | `js/98-app.js` | tela | ErrorBoundary, PageLoader, Router, App | ferramentas, queryClient.ts, toaster, tooltip |
| 90 | `client/src/main.tsx` | css/app.css | logica | — | App.tsx |
| 91 | `drizzle.config.ts` | `js/98-drizzle-config.js` | logica | Cria as tabelas no seu banco (Neon ou Supabase): coloque o endereço em DATABASE_URL e rode | — |
| 92 | `electron/antigo-preload.js` | `js/98-antigo-preload.js` | logica | SK Jurídico — Preload Electron Expõe APIs seguras para o renderer via contextBridge | — |
| 93 | `electron/main-antigo-1.7.0.js` | `js/98-main-antigo-1-7-0.js` | logica | SK Jurídico IA — Electron Main Process Versão: 1.7.0 Inicia o backend Express e abre a jan | — |
| 94 | `electron/voz.cjs` | `js/98-voz.js` | logica | 🗣 voz.cjs — a voz Francisco GRÁTIS, já DENTRO do programa do PC (não precisa de Python).  | — |
| 95 | `electron/main.cjs` | css/app.css | logica | ⚖️ SK Jurídico 1.7 para PC (.exe) — o programa liga o MOTOR (servidor) SOZINHO, por dentro | voz.cjs |
| 96 | `ferramentas/permissoes-android.cjs` | `js/98-permissoes-android.js` | logica | 🔓 Coloca o KIT COMPLETO de autorizações no APK (o GitHub roda isto antes de montar). Fica | — |
| 97 | `ferramentas/voltar-android.cjs` | `js/98-voltar-android.js` | logica | ⬅ Botão VOLTAR do celular dentro do APK: volta a página DENTRO do app (como no navegador). | — |
| 98 | `iniciar.mjs` | `js/98-iniciar.js` | logica | ⚖️ npm run dev — liga o SK Jurídico inteiro com UM comando: o SERVIDOR (8080) e a TELA (51 | — |
| 99 | `shared/modelos-ia.ts` | `js/98-modelos-ia.js` | logica | 🤖 Nomes dos modelos de IA num lugar só (15/11). Quando o Google ou a Anthropic mudarem os | — |
| 100 | `vite.config.ts` | `js/98-vite-config.js` | logica | ⚖️ SK Jurídico 1.7.1 (versão simplificada) — a TELA. npm run tela   → abre em http://local | — |
| 101 | `server/app.ts` | css/app.css | servidor | — | index.js, logger.js, local-config.js, storage.js |
| 102 | `server/cacador-erros.ts` | `js/98-cacador-erros.js` | servidor | 🐞 Caçador de erros — lado do SERVIDOR (só observa; não muda o funcionamento) - guarda os  | — |
| 103 | `server/file-storage.ts` | `js/98-file-storage.js` | servidor | SK Jurídico — FileStorage: armazenamento local em arquivo JSON Ativado automaticamente qua | storage.js, db.ts, local-config.js |
| 104 | `server/gemini-ponte.ts` | `js/98-gemini-ponte.js` | servidor | Ponte do Gemini — chave nova "AQ." (e a antiga "AIza"). O Google trocou o formato das chav | modelos-ia.ts |
| 105 | `server/gemini-reserva.ts` | `js/98-gemini-reserva.js` | servidor | 🛟 Reserva do Gemini (15/11): se o Google tirar um modelo do ar (erro 404 / NOT_FOUND), te | modelos-ia.ts |
| 106 | `server/lib/logger.ts` | `js/98-logger.js` | servidor | — | — |
| 107 | `server/index.ts` | `js/98-server.js` | servidor | — | app.ts, logger.ts |
| 108 | `server/local-config.ts` | `js/98-local-config.js` | servidor | detectKeyProvider, readLocalConfig, writeLocalConfig, getLocalConfig | — |
| 109 | `server/middleware/jwt-auth.ts` | `js/98-jwt-auth.js` | servidor | getJwtSecret, signToken, verifyToken, extractToken | — |
| 110 | `server/routes/ai.ts` | `js/98-ai.js` | servidor | GoogleGenAI, sanitizeKey, autoDetectProvider, truncateChatHistory | modelos-ia.ts, gemini-reserva.ts, storage.js, local-config.js |
| 111 | `server/routes/assinatura.ts` | `js/98-assinatura.js` | servidor | Assinatura Digital — BirdID + VIDaaS + A1/A3 (ITI) BirdID é uma plataforma de certificado  | storage.js, db.ts |
| 112 | `server/routes/auth-jwt.ts` | `js/98-auth-jwt.js` | servidor | Auth JWT — Autenticação multi-usuário com JWT POST /api/auth/escritorio/registro — Cria es | storage.js, db.ts, jwt-auth.js |
| 113 | `server/routes/colaborativo.ts` | `js/98-colaborativo.js` | servidor | SK Jurídico v1.6.0 — Modo Colaborativo (SSE + REST) Permite que múltiplos advogados editem | — |
| 114 | `server/routes/compat.ts` | `js/98-compat.js` | servidor | 🔧 compat.ts — rotas que a TELA do 1.7 chama e que o servidor do 1.7 não tinha (achadas pe | storage.js, db.ts |
| 115 | `server/routes/crud.ts` | `js/98-crud.js` | servidor | — | storage.js, db.ts |
| 116 | `server/routes/drive-sync.ts` | `js/98-drive-sync.js` | servidor | Google Drive Sync — Sincronização completa de documentos POST /api/drive/upload            | storage.js, db.ts |
| 117 | `server/routes/extra.ts` | `js/98-extra.js` | servidor | Extra routes migrated from ZIP2/routes.ts Covers: JWT, DataJud queries, Corporativo, PDPJ, | modelos-ia.ts, gemini-reserva.ts, storage.js, db.ts |
| 118 | `server/routes/health.ts` | `js/98-health.js` | servidor | — | — |
| 119 | `server/routes/index.ts` | `js/98-routes.js` | servidor | — | health.js, status.js, ai.js, upload.js |
| 120 | `server/routes/integracoes.ts` | `js/98-integracoes.js` | servidor | Integrações com sistemas jurídicos externos: e-SAJ, PROJUDI, SEEU, Eproc, PJud, PDPJ, CNJ  | storage.js, local-config.js |
| 121 | `server/routes/jurisprudencia.ts` | `js/98-jurisprudencia.js` | servidor | — | modelos-ia.ts, gemini-reserva.ts, storage.js |
| 122 | `server/routes/ollama.ts` | `js/98-ollama.js` | servidor | 🦙 Ollama — IA grátis rodando no PRÓPRIO computador (ou no Termux do celular). O servidor  | — |
| 123 | `server/routes/pje.ts` | `js/98-pje.js` | servidor | PJe — Processo Judicial Eletrônico Consulta de processos via API pública e WebService SOAP | storage.js |
| 124 | `server/routes/prazos.ts` | `js/98-prazos.js` | servidor | Prazos processuais + Push Notifications FCM GET    /api/prazos              — Lista prazos | storage.js, db.ts |
| 125 | `server/routes/settings.ts` | `js/98-settings.js` | servidor | sanitizeKey, flushBlock, isSensitive, maskValue | storage.js, local-config.js |
| 126 | `server/routes/status.ts` | `js/98-status.js` | servidor | Status e Health Check Estendido GET /api/status           — Status completo de todos os se | storage.js, db.ts |
| 127 | `server/routes/upload.ts` | `js/98-upload.js` | servidor | cleanHtml, extractRtf, extractOdt, extractEpub | storage.js |
| 128 | `server/storage.ts` | `js/98-storage.js` | servidor | reconnectDb, DatabaseStorage, uid, MemoryStorage | db.ts, local-config.js, file-storage.js |
| 129 | `client/index.html` | `js/98-client.js` | tela | SK Jurídico — Assistente IA | plano-b.js, cacador-erros.js, manifest.json, favicon.svg |
| 130 | `client/public/ferramentas/calculadora-sentenca.html` | `js/98-calculadora-sentenca.js` | tela | Calculadora da Sentença — Memória de cálculo | — |
| 131 | `client/public/ferramentas/colador.html` | `js/98-colador.js` | tela | Colador de Links — 🔗 Colador de Links | manifest.json |
| 132 | `client/public/ferramentas/meu-chat/css/app.css` | css/app.css | estilo | — | — |
| 133 | `client/public/ferramentas/meu-chat/index.html` | `js/98-meu-chat.js` | tela | Meu Chat | manifest.json, icon-192.png, app.css, 00-base.js |
| 134 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/css/app.css` | css/app.css | estilo | — | — |
| 135 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/index.html` | `js/98-meu-chat.js` | tela | Meu Chat | manifest.json, icon-192.png, app.css, 00-base.js |
| 136 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/css/app.css` | css/app.css | estilo | Caça-Bug — aparência. Cores do Mini SK (escuro), letras legíveis no celular | — |
| 137 | `client/public/ferramentas/mini-juridico/ferramentas/cacabug/index.html` | `js/98-cacabug.js` | tela | Caça-Bug | manifest.json, icon-192.png, app.css, 00-core.js |
| 138 | `client/public/ferramentas/mini-juridico/ferramentas/calculadora-sentenca.html` | `js/98-calculadora-sentenca.js` | tela | Calculadora da Sentença — Memória de cálculo | — |
| 139 | `client/public/ferramentas/mini-juridico/ferramentas/colador.html` | `js/98-colador.js` | tela | Colador de Links — 🔗 Colador de Links | — |
| 140 | `client/public/ferramentas/mini-juridico/ferramentas/colecionador.html` | `js/98-colecionador.js` | tela | Colecionador de Comandos | — |
| 141 | `client/public/ferramentas/mini-juridico/ferramentas/comparador.html` | `js/98-comparador.js` | tela | Comparador de Versões — ⚖️ Comparador de Versões | — |
| 142 | `client/public/ferramentas/mini-juridico/ferramentas/comunicacoes.html` | `js/98-comunicacoes.js` | tela | Comunicações Processuais — ⚖️ Comunicações Processuais | — |
| 143 | `client/public/ferramentas/mini-juridico/ferramentas/extrator.html` | `js/98-extrator.js` | tela | Extrator de Sites — 🛠️ Extrator de Sites | — |
| 144 | `client/public/ferramentas/mini-juridico/ferramentas/juntador.html` | `js/98-juntador.js` | tela | Juntador de Arquivos — 🧩 Juntador de Arquivos | — |
| 145 | `client/public/ferramentas/mini-juridico/ferramentas/laboratorio.html` | `js/98-laboratorio.js` | tela | Laboratório HTML — Advocacia Previdenciária | — |
| 146 | `client/public/ferramentas/mini-juridico/ferramentas/limpador.html` | `js/98-limpador.js` | tela | Limpador de Processos — Limpador de Processos | — |
| 147 | `client/public/ferramentas/mini-juridico/ferramentas/organizador.html` | `js/98-organizador.js` | tela | Organizador de Documentos — 📑 Organizador de Documentos | — |
| 148 | `client/public/ferramentas/mini-juridico/ferramentas/perito.html` | `js/98-perito.js` | tela | Perito de Metadados — Perito de Metadados | — |
| 149 | `client/public/ferramentas/mini-juridico/ferramentas/verificador-citacoes.html` | `js/98-verificador-citacoes.js` | tela | Verificador de Citações | — |
| 150 | `client/public/ferramentas/mini-juridico/css/app.css` | css/app.css | estilo | Assistente Jurídico — visual: azul-tinta e papel. Feito para o celular primeiro | — |
| 151 | `client/public/ferramentas/mini-juridico/index.html` | `js/98-mini-juridico.js` | tela | Assistente Jurídico | manifest.json, icon-192.png, app.css, jszip.min.js |
| 152 | `client/public/ferramentas/montador-universal.html` | `js/98-montador-universal.js` | tela | Montador Universal — 🧩 Montador Universal | — |
| 153 | `client/public/ferramentas/verificador-citacoes.html` | `js/98-verificador-citacoes.js` | tela | Verificador de Citações | — |
| 154 | `client/public/ollama.html` | `js/98-ollama.js` | tela | 🦙 Ollama — SK Jurídico — 🦙 Ollama — IA grátis no seu aparelho | — |
| 155 | `client/src/components/chave-ajuda.tsx` | `js/98-chave-ajuda.js` | tela | ChaveAjuda, escolher, ver | chaves |
| 156 | `client/src/components/ollama-card.tsx` | `js/98-ollama-card.js` | tela | 🦙 Ollama — IA grátis no próprio computador (ou no Termux do celular), sem chave e sem int | button, card, use-toast |
| 157 | `client/src/components/pwa-install.tsx` | `js/98-pwa-install.js` | tela | PwaInstallBanner, handler, handleInstall, handleDismiss | button |
| 158 | `client/src/components/theme-provider.tsx` | `js/98-theme-provider.js` | tela | ThemeProvider, toggleTheme, useTheme | — |
| 159 | `client/src/components/theme-toggle.tsx` | `js/98-theme-toggle.js` | tela | ThemeToggle | button, theme-provider |
| 160 | `client/src/components/tiptap-editor.tsx` | `js/98-tiptap-editor.js` | tela | parseExtraStyles, TipTapEditor | utils, button, toggle, dropdown-menu |
| 161 | `client/src/components/ui/accordion.tsx` | `js/98-accordion.js` | tela | — | utils |
| 162 | `client/src/components/ui/alert-dialog.tsx` | `js/98-alert-dialog.js` | tela | AlertDialogHeader, AlertDialogFooter | utils, button |
| 163 | `client/src/components/ui/alert.tsx` | `js/98-alert.js` | tela | — | utils |
| 164 | `client/src/components/ui/aspect-ratio.tsx` | `js/98-aspect-ratio.js` | tela | — | — |
| 165 | `client/src/components/ui/avatar.tsx` | `js/98-avatar.js` | tela | — | utils |
| 166 | `client/src/components/ui/badge.tsx` | `js/98-badge.js` | tela | Badge | utils |
| 167 | `client/src/components/ui/breadcrumb.tsx` | `js/98-breadcrumb.js` | tela | BreadcrumbSeparator, BreadcrumbEllipsis | utils |
| 168 | `client/src/components/ui/button-group.tsx` | `js/98-button-group.js` | tela | ButtonGroup, ButtonGroupText, ButtonGroupSeparator | utils, separator |
| 169 | `client/src/components/ui/button.tsx` | `js/98-button.js` | tela | — | utils |
| 170 | `client/src/components/ui/calendar.tsx` | `js/98-calendar.js` | tela | Calendar, CalendarDayButton | utils, button |
| 171 | `client/src/components/ui/card.tsx` | `js/98-card.js` | tela | — | utils |
| 172 | `client/src/components/ui/carousel.tsx` | `js/98-carousel.js` | tela | useCarousel | utils, button |
| 173 | `client/src/components/ui/chart.tsx` | `js/98-chart.js` | tela | useChart, ChartStyle, getPayloadConfigFromPayload | utils |
| 174 | `client/src/components/ui/checkbox.tsx` | `js/98-checkbox.js` | tela | — | utils |
| 175 | `client/src/components/ui/collapsible.tsx` | `js/98-collapsible.js` | tela | — | — |
| 176 | `client/src/components/ui/command.tsx` | `js/98-command.js` | tela | CommandDialog, CommandShortcut | utils, dialog |
| 177 | `client/src/components/ui/context-menu.tsx` | `js/98-context-menu.js` | tela | ContextMenuShortcut | utils |
| 178 | `client/src/components/ui/dialog.tsx` | `js/98-dialog.js` | tela | DialogHeader, DialogFooter | utils |
| 179 | `client/src/components/ui/drawer.tsx` | `js/98-drawer.js` | tela | Drawer, DrawerHeader, DrawerFooter | utils |
| 180 | `client/src/components/ui/dropdown-menu.tsx` | `js/98-dropdown-menu.js` | tela | DropdownMenuShortcut | utils |
| 181 | `client/src/components/ui/empty.tsx` | `js/98-empty.js` | tela | Empty, EmptyHeader, EmptyMedia, EmptyTitle | utils |
| 182 | `client/src/components/ui/field.tsx` | `js/98-field.js` | tela | FieldSet, FieldLegend, FieldGroup, Field | utils, label, separator |
| 183 | `client/src/components/ui/form.tsx` | `js/98-form.js` | tela | useFormField | utils, label |
| 184 | `client/src/components/ui/hover-card.tsx` | `js/98-hover-card.js` | tela | — | utils |
| 185 | `client/src/components/ui/input-group.tsx` | `js/98-input-group.js` | tela | InputGroup, InputGroupAddon, InputGroupButton, InputGroupText | utils, button, input, textarea |
| 186 | `client/src/components/ui/input-otp.tsx` | `js/98-input-otp.js` | tela | — | utils |
| 187 | `client/src/components/ui/input.tsx` | `js/98-input.js` | tela | — | utils |
| 188 | `client/src/components/ui/item.tsx` | `js/98-item.js` | tela | ItemGroup, ItemSeparator, Item, ItemMedia | utils, separator |
| 189 | `client/src/components/ui/kbd.tsx` | `js/98-kbd.js` | tela | Kbd, KbdGroup | utils |
| 190 | `client/src/components/ui/label.tsx` | `js/98-label.js` | tela | — | utils |
| 191 | `client/src/components/ui/menubar.tsx` | `js/98-menubar.js` | tela | MenubarMenu, MenubarGroup, MenubarPortal, MenubarRadioGroup | utils |
| 192 | `client/src/components/ui/navigation-menu.tsx` | `js/98-navigation-menu.js` | tela | — | utils |
| 193 | `client/src/components/ui/pagination.tsx` | `js/98-pagination.js` | tela | Pagination, PaginationLink, PaginationPrevious, PaginationNext | utils, button |
| 194 | `client/src/components/ui/popover.tsx` | `js/98-popover.js` | tela | — | utils |
| 195 | `client/src/components/ui/progress.tsx` | `js/98-progress.js` | tela | — | utils |
| 196 | `client/src/components/ui/radio-group.tsx` | `js/98-radio-group.js` | tela | — | utils |
| 197 | `client/src/components/ui/resizable.tsx` | `js/98-resizable.js` | tela | ResizablePanelGroup, ResizableHandle | utils |
| 198 | `client/src/components/ui/scroll-area.tsx` | `js/98-scroll-area.js` | tela | — | utils |
| 199 | `client/src/components/ui/select.tsx` | `js/98-select.js` | tela | — | utils |
| 200 | `client/src/components/ui/separator.tsx` | `js/98-separator.js` | tela | — | utils |
| 201 | `client/src/components/ui/sheet.tsx` | `js/98-sheet.js` | tela | SheetHeader, SheetFooter | utils |
| 202 | `client/src/components/ui/sidebar.tsx` | `js/98-sidebar.js` | tela | useSidebar, SidebarProvider, handleKeyDown, Sidebar | use-mobile, utils, button, input |
| 203 | `client/src/components/ui/skeleton.tsx` | `js/98-skeleton.js` | tela | Skeleton | utils |
| 204 | `client/src/components/ui/slider.tsx` | `js/98-slider.js` | tela | — | utils |
| 205 | `client/src/components/ui/sonner.tsx` | `js/98-sonner.js` | tela | Toaster | — |
| 206 | `client/src/components/ui/spinner.tsx` | `js/98-spinner.js` | tela | Spinner | utils |
| 207 | `client/src/components/ui/switch.tsx` | `js/98-switch.js` | tela | — | utils |
| 208 | `client/src/components/ui/table.tsx` | `js/98-table.js` | tela | — | utils |
| 209 | `client/src/components/ui/tabs.tsx` | `js/98-tabs.js` | tela | — | utils |
| 210 | `client/src/components/ui/textarea.tsx` | `js/98-textarea.js` | tela | — | utils |
| 211 | `client/src/components/ui/toast.tsx` | `js/98-toast.js` | tela | — | utils |
| 212 | `client/src/components/ui/toaster.tsx` | `js/98-toaster.js` | tela | Toaster | use-toast, toast |
| 213 | `client/src/components/ui/toggle-group.tsx` | `js/98-toggle-group.js` | tela | — | utils, toggle |
| 214 | `client/src/components/ui/toggle.tsx` | `js/98-toggle.js` | tela | — | utils |
| 215 | `client/src/components/ui/tooltip.tsx` | `js/98-tooltip.js` | tela | — | utils |
| 216 | `client/src/pages/admin.tsx` | `js/98-admin.js` | tela | AdminPage, loadAll, loadEnv, handleSetEnv | button, input, label, badge |
| 217 | `client/src/pages/assinatura.tsx` | `js/98-assinatura.js` | tela | AssinaturaPage, handleGerarHash, handleAutorizarBirdId, handleAssinarBirdId | button, input, label, card |
| 218 | `client/src/pages/auditoria-financeira.tsx` | `js/98-auditoria-financeira.js` | tela | AuditoriaFinanceira | button |
| 219 | `client/src/pages/codigo.tsx` | `js/98-codigo.js` | tela | detectProvider, CodeBlock, doCopy, RenderText | button, textarea, input, label |
| 220 | `client/src/pages/colaborativo.tsx` | `js/98-colaborativo.js` | tela | SK Jurídico v1.6.0 — Modo Colaborativo Múltiplos advogados editam o mesmo documento em tem | button, input, badge, card |
| 221 | `client/src/pages/comparador-juridico.tsx` | `js/98-comparador-juridico.js` | tela | ComparadorJuridico | button |
| 222 | `client/src/pages/comunicacoes-cnj.tsx` | `js/98-comunicacoes-cnj.js` | tela | parseItem, ComunicacoesCnj, buscar, toggleExpand | button, input, card, badge |
| 223 | `client/src/pages/configuracoes.tsx` | `js/98-configuracoes.js` | tela | Configuracoes, toggleShow, setField, handleSave | button, input, label, badge |
| 224 | `client/src/pages/consulta-corporativo.tsx` | `js/98-consulta-corporativo.js` | tela | ConsultaCorporativo, formatCpf, searchAdvogado, searchMagistrados | button, input, card, select |
| 225 | `client/src/pages/consulta-pdpj.tsx` | `js/98-consulta-pdpj.js` | tela | ConsultaPdpj, formatCpf, baseBody, testConnection | button, input, card, badge |
| 226 | `client/src/pages/consulta-processual.tsx` | `js/98-consulta-processual.js` | tela | formatDate, formatDateShort, formatProcessoNumber, ConsultaProcessual | button, input, card, select |
| 227 | `client/src/pages/ementas.tsx` | `js/98-ementas.js` | tela | Ementas, openNew, openEdit, handleSubmit | button, input, textarea, label |
| 228 | `client/src/pages/escritorio.tsx` | `js/98-escritorio.js` | tela | EscritorioPage, authHeaders, checkAuth, loadPerfil | button, input, label, card |
| 229 | `client/src/pages/ferramentas.tsx` | `js/98-ferramentas.js` | tela | base, Topo, FerramentasLista, FerramentaAberta | button |
| 230 | `client/src/pages/filtrador.tsx` | `js/98-filtrador.js` | tela | saveLS, loadLS, cleanMarkdownNoise, splitParagraphs | button, textarea, input, label |
| 231 | `client/src/pages/historico.tsx` | `js/98-historico.js` | tela | Historico, formatDate | button, input, badge, card |
| 232 | `client/src/pages/jurisprudencia.tsx` | `js/98-jurisprudencia.js` | tela | Jurisprudencia, updateFormat, handler, resetPromptTplForm | tiptap-editor, button, input, textarea |
| 233 | `client/src/pages/legal-assistant.tsx` | `js/98-legal-assistant.js` | tela | LegalAssistant, updateFormat, handler, iniciarDitado | chave-ajuda, chaves, tiptap-editor, button |
| 234 | `client/src/pages/login.tsx` | `js/98-login.js` | tela | LoginPage, handleSubmit | card, button, input, use-toast |
| 235 | `client/src/pages/not-found.tsx` | `js/98-not-found.js` | tela | NotFound | card, button |
| 236 | `client/src/pages/painel-processos.tsx` | `js/98-painel-processos.js` | tela | formatProcessoNumber, formatDate, formatDateTime, detectTribunal | button, input, card, badge |
| 237 | `client/src/pages/pje.tsx` | `js/98-pje.js` | tela | PjePage, handleBuscarNumero, handleBuscarPartes, handleCarregarMovimentos | button, input, label, card |
| 238 | `client/src/pages/playground.tsx` | `js/98-playground.js` | tela | lerLocais, gravarLocais, ehLocal, App | button, tabs, input, use-toast |
| 239 | `client/src/pages/prazos.tsx` | `js/98-prazos.js` | tela | diasRestantes, formatDate, PrazosPage, load | button, input, label, card |
| 240 | `client/src/pages/previdenciario.tsx` | `js/98-previdenciario.js` | tela | naturezaLabel, naturezaBadge, parseValorBR, fmtBR | use-toast, button, badge, theme-toggle |
| 241 | `client/src/pages/robo-djen.tsx` | `js/98-robo-djen.js` | tela | RoboDjenPage, gerarToken, copiarToken, buscarOAB | button, input, card, badge |
| 242 | `client/src/pages/status.tsx` | `js/98-status.js` | tela | StatusBadge, ConfigBadge, StatusPage, load | button, card, badge |
| 243 | `client/src/pages/templates-juridicos.tsx` | `js/98-templates-juridicos.js` | tela | TemplatesJuridicosPage, selecionarTemplate, copiarTemplate, usarNoEditor | button, input, badge, card |
| 244 | `client/src/pages/token-generator.tsx` | `js/98-token-generator.js` | tela | TokenGenerator, formatCpf, generateToken, copyToClipboard | button, input, card, badge |
| 245 | `client/src/pages/tramitacao.tsx` | `js/98-tramitacao.js` | tela | fmt, fmtPhone, TramitacaoPage, handleTestConnection | button, input, card, badge |
| 246 | `client/src/index.css` | css/app.css | estilo | — | — |

## 4. Montar passo a passo (cada bloco é um pedido pronto: 📋 Copiar → colar na IA)

### Passo 0 — combinar as regras com a IA

```text
Vamos recriar o app "SK Jurídico — Assistente IA" como HTML MODULAR, que abre pelo index.html, sem servidor e sem nada da Replit.
Regras: (1) index.html chama os arquivos js/ na ordem, antes do </body>; (2) js/00-core.js cria window.APP com APP.registrar(modulo), APP.guardar(chave, valor) em IndexedDB/localStorage e APP.avisar(texto); (3) cada arquivo js/NN-nome.js cuida de UM assunto, começa com (function (APP) { e termina com })(window.APP); (4) js/99-app.js vem por último e monta a tela com os módulos registrados; (5) textos em português do Brasil.
Vou pedir UM arquivo por vez. Responda só com o arquivo completo, sem cortar nada. Primeiro: crie index.html, css/app.css e js/00-core.js.
```

### Passo 1 — `js/10-schema.js` (era `shared/schema.ts`, 254 linhas)

```text
Crie js/10-schema.js. Ele é uma parte de dados do app.
O original usava as bibliotecas drizzle-orm, drizzle-zod, zod: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 2 — `js/15-db.js` (era `shared/db.ts`, 19 linhas)

```text
Crie js/15-db.js. Ele é uma parte de dados do app.
Ele usa o que já foi criado em: js/10-schema.js (pelo APP).
O original usava as bibliotecas drizzle-orm, pg: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 3 — `js/20-build-server.js` (era `build-server.mjs`, 132 linhas)

```text
Crie js/20-build-server.js. Ele é uma parte de logica do app.
No app original ele tinha estas funções/partes: buildAll.
O original usava as bibliotecas node:module, node:path, node:url, esbuild, esbuild-plugin-pino, node:fs: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 4 — `js/25-capacitor-config.js` (era `capacitor.config.ts`, 89 linhas)

```text
Crie js/25-capacitor-config.js. Ele é uma parte de logica do app.
O original usava as bibliotecas @capacitor/cli: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 5 — `js/30-cacador-erros.js` (era `client/public/cacador-erros.js`, 142 linhas)

```text
Crie js/30-cacador-erros.js. Ele faz: 🐞 CAÇADOR DE ERROS — só observa, não muda nada no Jurídico. Anota sozinho: - erros da página (vermelhos do console, falhas no código) - chamadas ao servidor que deram errado (/api…): o endereço, o código.
No app original ele tinha estas funções/partes: esconder, texto, anotar, explicar, buscarServidor, css, atualizarBotao, relatorio, esc, desenhar, montar.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 6 — `js/35-base.js` (era `client/public/ferramentas/meu-chat/js/00-base.js`, 43 linhas)

```text
Crie js/35-base.js. Ele faz: Meu Chat — 00-base.js: peças comuns (MC).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 7 — `js/40-banco.js` (era `client/public/ferramentas/meu-chat/js/10-banco.js`, 26 linhas)

```text
Crie js/40-banco.js. Ele faz: Meu Chat — 10-banco.js: onde tudo fica guardado (IndexedDB do aparelho — não some ao fechar).
No app original ele tinha estas funções/partes: abrir, req, loja.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 8 — `js/45-provedores.js` (era `client/public/ferramentas/meu-chat/js/20-provedores.js`, 225 linhas)

```text
Crie js/45-provedores.js. Ele faz: Meu Chat — 20-provedores.js: conversar com as IAs (Gemini, Groq, OpenRouter, OpenAI, DeepSeek, Claude). - Várias chaves; quando uma acaba (limite/cota), passa sozinho para a próxima ("revezar"). - Busca a lista de modelos de verdade na hora de testar a chave (nada de nome velho chumbado). - As chaves ficam SÓ neste aparelho.
No app original ele tinha estas funções/partes: detectar, procurarOllama, chaves, salvarChaves, pontoGemini, listarModelos, modeloDe, testarChave, erroLegivel, corsAviso, ehLimite, cabAnthropic, lerSSE, pedir, parcial, conversar.
Ele chamava estes endereços: http://127.0.0.1:11434/api/tags. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 9 — `js/50-memoria.js` (era `client/public/ferramentas/meu-chat/js/30-memoria.js`, 59 linhas)

```text
Crie js/50-memoria.js. Ele faz: Meu Chat — 30-memoria.js: 🧠 a memória que vai junto em TODA conversa. A IA guarda sozinha o que for importante escrevendo [[lembrar: …]] no fim da resposta (o app tira isso do texto, guarda e mostra "🧠 guardei"). [[esquecer: …]] apaga.
No app original ele tinha estas funções/partes: texto, salvar, lembrar, esquecer, aplicarMarcas, sistema, abrir.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 10 — `js/55-contextos.js` (era `client/public/ferramentas/meu-chat/js/33-contextos.js`, 178 linhas)

```text
Crie js/55-contextos.js. Ele faz: Meu Chat — 33-contextos.js: 📌 CONTEXTOS — "cartões" de assunto que você LIGA e DESLIGA. Diferente da 🧠 memória (que vale para sempre e vai em tudo): um contexto é o resumo de um assunto ou de uma conversa (por exemplo, o que você vinha fazendo com o Claude), para a IA não começar do zero. Ligado = vai junto em toda conversa. Desligado = fica guardado, sem gastar.
No app original ele tinha estas funções/partes: lista, gravar, semear, esconder, tokens, ligados, texto, pintarChip, pintar, novo, clique.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 11 — `js/60-jeito.js` (era `client/public/ferramentas/meu-chat/js/35-jeito.js`, 56 linhas)

```text
Crie js/60-jeito.js. Ele faz: Meu Chat — 35-jeito.js: 🎭 O JEITO DE CADA IA. Para não ter "mudança drástica" quando troca de IA: um jeito de conversar que vale para TODAS (parceiro, calmo, honesto) e, se quiser, um jeito só de uma (ex.: o Perplexity como pesquisador jurídico que sempre traz as fontes). Tudo editável em ⚙️ → 🎭 Jeito de cada IA.
No app original ele tinha estas funções/partes: geral, deUma, texto, pintar.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 12 — `js/65-voz.js` (era `client/public/ferramentas/meu-chat/js/40-voz.js`, 219 linhas)

```text
Crie js/65-voz.js. Ele faz: Meu Chat — 40-voz.js: 🎤 falar (ditado) e 🔊 ouvir a resposta. 🔊 DOIS "motores" de voz (⚙️ → Voz): - 📱 "Voz do aparelho" (o padrão): funciona com QUALQUER IA (Gemini, Groq, Claude, Ollama…), grátis e sem limite. Você escolhe a voz (as ⭐ são as naturais), a velocidade e o tom.
No app original ele tinha estas funções/partes: podeOuvir, ouvir, parar, marcar, paraFala, pedacos, noPC, motor, temAndroid, temNavegador, natural, vozesAparelho, cfgVoz, falarFrase, enfileirar, verificarFim, pararAparelho, fluxo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 13 — `js/70-internet.js` (era `client/public/ferramentas/meu-chat/js/50-internet.js`, 58 linhas)

```text
Crie js/70-internet.js. Ele faz: Meu Chat — 50-internet.js: 🌐 pesquisar e 🔗 ler links. - Gemini e Claude pesquisam sozinhos (a busca vem embutida neles). - As outras IAs: usa a SUA chave de busca (Serper, Tavily ou Brave), se tiver, e manda os resultados junto. - Link na mensagem: o app lê a página (pelo leitor r.jina.ai, grátis) e manda o texto para a IA.
No app original ele tinha estas funções/partes: buscar, lerLink, preparar.
Ele chamava estes endereços: https://google.serper.dev/search, https://api.tavily.com/search, https://api.search.brave.com/res/v1/web/search?count=8&country=BR&search_lang=pt-br&q=, https://r.jina.ai/. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 14 — `js/75-previa.js` (era `client/public/ferramentas/meu-chat/js/60-previa.js`, 72 linhas)

```text
Crie js/75-previa.js. Ele faz: Meu Chat — 60-previa.js: 👁 ver o código funcionando, na hora. - HTML: abre a página como ela é. - TSX / JSX (React): monta com React + Babel + Tailwind (pela internet) e mostra o componente. Os erros aparecem embaixo, em vermelho.
No app original ele tinha estas funções/partes: paginaHTML, paginaReact, falha, req, App, tipoDe, abrir.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 15 — `js/80-texto.js` (era `client/public/ferramentas/meu-chat/js/70-texto.js`, 45 linhas)

```text
Crie js/80-texto.js. Ele faz: Meu Chat — 70-texto.js: mostra a resposta da IA bonitinha (negrito, listas, links, blocos de código com 📋 copiar, ⤓ baixar e 👁 ver funcionando).
No app original ele tinha estas funções/partes: inline, render, ligar.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 16 — `js/85-chat.js` (era `client/public/ferramentas/meu-chat/js/80-chat.js`, 250 linhas)

```text
Crie js/85-chat.js. Ele faz: Meu Chat — 80-chat.js: a conversa (mensagens, fotos, mandar, parar, lista de conversas). Cada conversa fica guardada no aparelho. Vai para a IA: a memória + as últimas mensagens.
No app original ele tinha estas funções/partes: nova, abrirConversa, guardar, reduzir, anexar, pintarAnexos, htmlMsg, dedup, hora, pintar, mandar, responder, depois, comparar, juntar, tela, escolherComparar, resumirSePrecisar.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 17 — `js/90-config.js` (era `client/public/ferramentas/meu-chat/js/85-config.js`, 106 linhas)

```text
Crie js/90-config.js. Ele faz: Meu Chat — 85-config.js: ⚙️ chaves das IAs, modelo, busca, voz, instruções, tema.
No app original ele tinha estas funções/partes: opcoesVoz, pintar, clique, mudou, aplicarTema, abrir.
Ele chamava estes endereços: voz-francisco.py. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 18 — `js/91-cofre.js` (era `client/public/ferramentas/meu-chat/js/87-cofre.js`, 89 linhas)

```text
Crie js/91-cofre.js. Ele faz: Meu Chat — 87-cofre.js: 🔐 Cofre de chaves. Mostra cada chave guardada (👁 ver, 📋 copiar) e leva SÓ as chaves para outro app/aparelho num arquivo trancado com senha — o mesmo arquivo do Mini SK (js/lib/cofre-arquivo.js).
No app original ele tinha estas funções/partes: todas, pintar, status, conteudo, baixar, trazer.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 19 — `js/92-backup.js` (era `client/public/ferramentas/meu-chat/js/90-backup.js`, 44 linhas)

```text
Crie js/92-backup.js. Ele faz: Meu Chat — 90-backup.js: 💾 backup de tudo (conversas + memória + ajustes) e restaurar SEM APAGAR NADA.
No app original ele tinha estas funções/partes: gerar, baixar, restaurar.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 20 — `js/93-ponte-lab.js` (era `client/public/ferramentas/meu-chat/js/95-ponte-lab.js`, 20 linhas)

```text
Crie js/93-ponte-lab.js. Ele faz: 🔬 Ponte com o Laboratório: quando o Meu Chat está DENTRO do Laboratório (aba 🤖 IA), o Laboratório pode mandar texto para a caixa de escrever (o plano do projeto, a memória, a comparação A × B). Só aceita mensagens da própria página (mesmo endereço).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 21 — `js/94-cofre-arquivo.js` (era `client/public/ferramentas/meu-chat/js/lib/cofre-arquivo.js`, 61 linhas)

```text
Crie js/94-cofre-arquivo.js. Ele faz: 🔐 Arquivo de chaves do Maikon — o MESMO formato no Mini SK, no Meu Chat e no que vier depois. Guarda SÓ as chaves (IA, GitHub, Expo, pesquisa e "Minhas chaves"), trancadas com uma senha sua (AES-GCM 256 + PBKDF2 com 250 mil voltas — sem a senha, o arquivo não abre). Assim dá para levar as chaves de um app/aparelho para outro sem passar pelo WhatsApp.
No app original ele tinha estas funções/partes: b64, deB64, chaveDaSenha, normal, selar, abrir, contar, mascara.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 22 — `js/95-guia-maikon.js` (era `client/public/ferramentas/meu-chat/js/lib/guia-maikon.js`, 117 linhas)

```text
Crie js/95-guia-maikon.js. Ele faz: 🧭 Guia das ferramentas do Maikon — o MESMO texto em todos os apps (Mini SK, Meu Chat…). A IA de cada app lê isto sozinha: assim ela já sabe o que ele tem, para que serve cada coisa, e quando é melhor mandar para outra ferramenta ou "levar para o Claude". Para atualizar: troque este arquivo nos apps (o Claude manda a versão nova junto).
No app original ele tinha estas funções/partes: resumoParaClaude, esconder.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 23 — `js/96-voz-francisco.js` (era `client/public/ferramentas/meu-chat/voz-francisco.py`, 134 linhas)

```text
Crie js/96-voz-francisco.js. Ele faz: !/usr/bin/env python3 -*- coding: utf-8 -*-.
No app original ele tinha estas funções/partes: _listar, _falar, Voz, _cabecalhos, do_OPTIONS, _json, _pedido, do_GET, do_POST, _tratar, log_message.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 24 — `js/97-ai-code-studio.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/ai-code-studio.js`, 3 linhas)

```text
Crie js/97-ai-code-studio.js. Ele faz: Ferramenta do Caça-Bug — gerada a partir do HTML original (não edite aqui; edite o original e rode montar.py).
No app original ele tinha estas funções/partes: est, uid, isMobile, escapeHtml, copyText, activeConv, MODULE_Storage, save, saveSoon, load, normMemory, stamp, download, exportAll, importBackup, handleImport, MODULE_Provider, models.
Ele chamava estes endereços: https://api.anthropic.com/v1/messages, https://api.anthropic.com/v1/models?limit=100, https://google.serper.dev/search. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 25 — `js/98-analisador-universal.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/analisador-universal.js`, 3 linhas)

```text
Crie js/98-analisador-universal.js. Ele faz: Ferramenta do Caça-Bug — gerada a partir do HTML original (não edite aqui; edite o original e rode montar.py).
No app original ele tinha estas funções/partes: handleFileInput, importZip, handleFolderInput, tryDecodeText, renderTree, buildTree, renderNode, countFiles, toggleFolder, expandAll, collapseAll, filterFiles, getFileIcon, formatSize, openFile, closeTab, renderTabs, renderEditor.
O original usava as bibliotecas @capacitor/cli: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 26 — `js/98-cirurgiao.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/cirurgiao.js`, 3 linhas)

```text
Crie js/98-cirurgiao.js. Ele faz: Ferramenta do Caça-Bug — gerada a partir do HTML original (não edite aqui; edite o original e rode montar.py).
No app original ele tinha estas funções/partes: esc, fmtB, fmtN, usd, agora, pausa, tokensDe, extDe, decode, pareceBinario, inflate, lerZip, CRC, crc32, escreverZip, baixar, copiar, status.
Ele chamava estes endereços: ${c.base}/models/${encodeURIComponent(c.modelo)}:generateContent, ${c.base}/messages, ${c.base}/chat/completions, https://registry.npmjs.org/, https://registry.npmjs.org/-/v1/search?size=20&text=, https://pypi.org/pypi/. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 27 — `js/98-gerador-eas.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/gerador-eas.js`, 3 linhas)

```text
Crie js/98-gerador-eas.js. Ele faz: Ferramenta do Caça-Bug — gerada a partir do HTML original (não edite aqui; edite o original e rode montar.py).
No app original ele tinha estas funções/partes: switchTab, autoId, atualizar, importarProjeto, preencherDados, gerarTudo, renderArquivos, copiar, exportarZip, fileIcon, esc, escHtml, loadJSZ.
O original usava as bibliotecas @capacitor/cli: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 28 — `js/98-limpador.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/limpador.js`, 3 linhas)

```text
Crie js/98-limpador.js. Ele faz: Ferramenta do Caça-Bug — gerada a partir do HTML original (não edite aqui; edite o original e rode montar.py).
No app original ele tinha estas funções/partes: esc, fmt, linhasDaPagina, lerPdf, lerTxt, progresso, adicionar, regrasAtivas, minhasRegras, normLinha, acharRepetidas, limparPagina, processar, montarRegras, montarRepetidas, aplicar, faixas, verPagina.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 29 — `js/98-base.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/00-base.js`, 43 linhas)

```text
Crie js/98-base.js. Ele faz: Meu Chat — 00-base.js: peças comuns (MC).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 30 — `js/98-banco.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/10-banco.js`, 26 linhas)

```text
Crie js/98-banco.js. Ele faz: Meu Chat — 10-banco.js: onde tudo fica guardado (IndexedDB do aparelho — não some ao fechar).
No app original ele tinha estas funções/partes: abrir, req, loja.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 31 — `js/98-provedores.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/20-provedores.js`, 203 linhas)

```text
Crie js/98-provedores.js. Ele faz: Meu Chat — 20-provedores.js: conversar com as IAs (Gemini, Groq, OpenRouter, OpenAI, DeepSeek, Claude). - Várias chaves; quando uma acaba (limite/cota), passa sozinho para a próxima ("revezar"). - Busca a lista de modelos de verdade na hora de testar a chave (nada de nome velho chumbado). - As chaves ficam SÓ neste aparelho.
No app original ele tinha estas funções/partes: detectar, procurarOllama, chaves, salvarChaves, pontoGemini, listarModelos, modeloDe, testarChave, erroLegivel, ehLimite, cabAnthropic, lerSSE, pedir, parcial, conversar.
Ele chamava estes endereços: http://127.0.0.1:11434/api/tags. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 32 — `js/98-memoria.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/30-memoria.js`, 54 linhas)

```text
Crie js/98-memoria.js. Ele faz: Meu Chat — 30-memoria.js: 🧠 a memória que vai junto em TODA conversa. A IA guarda sozinha o que for importante escrevendo [[lembrar: …]] no fim da resposta (o app tira isso do texto, guarda e mostra "🧠 guardei"). [[esquecer: …]] apaga.
No app original ele tinha estas funções/partes: texto, salvar, lembrar, esquecer, aplicarMarcas, sistema, abrir.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 33 — `js/98-voz.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/40-voz.js`, 190 linhas)

```text
Crie js/98-voz.js. Ele faz: Meu Chat — 40-voz.js: 🎤 falar (ditado) e 🔊 ouvir a resposta. 🔊 DOIS "motores" de voz (⚙️ → Voz): - 📱 "Voz do aparelho" (o padrão): funciona com QUALQUER IA (Gemini, Groq, Claude, Ollama…), grátis e sem limite. Você escolhe a voz (as ⭐ são as naturais), a velocidade e o tom.
No app original ele tinha estas funções/partes: podeOuvir, ouvir, parar, marcar, paraFala, pedacos, motor, temAndroid, temNavegador, natural, vozesAparelho, cfgVoz, falarFrase, enfileirar, verificarFim, pararAparelho, fluxo, pegar.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 34 — `js/98-internet.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/50-internet.js`, 58 linhas)

```text
Crie js/98-internet.js. Ele faz: Meu Chat — 50-internet.js: 🌐 pesquisar e 🔗 ler links. - Gemini e Claude pesquisam sozinhos (a busca vem embutida neles). - As outras IAs: usa a SUA chave de busca (Serper, Tavily ou Brave), se tiver, e manda os resultados junto. - Link na mensagem: o app lê a página (pelo leitor r.jina.ai, grátis) e manda o texto para a IA.
No app original ele tinha estas funções/partes: buscar, lerLink, preparar.
Ele chamava estes endereços: https://google.serper.dev/search, https://api.tavily.com/search, https://api.search.brave.com/res/v1/web/search?count=8&country=BR&search_lang=pt-br&q=, https://r.jina.ai/. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 35 — `js/98-previa.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/60-previa.js`, 72 linhas)

```text
Crie js/98-previa.js. Ele faz: Meu Chat — 60-previa.js: 👁 ver o código funcionando, na hora. - HTML: abre a página como ela é. - TSX / JSX (React): monta com React + Babel + Tailwind (pela internet) e mostra o componente. Os erros aparecem embaixo, em vermelho.
No app original ele tinha estas funções/partes: paginaHTML, paginaReact, falha, req, App, tipoDe, abrir.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 36 — `js/98-texto.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/70-texto.js`, 45 linhas)

```text
Crie js/98-texto.js. Ele faz: Meu Chat — 70-texto.js: mostra a resposta da IA bonitinha (negrito, listas, links, blocos de código com 📋 copiar, ⤓ baixar e 👁 ver funcionando).
No app original ele tinha estas funções/partes: inline, render, ligar.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 37 — `js/98-chat.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/80-chat.js`, 169 linhas)

```text
Crie js/98-chat.js. Ele faz: Meu Chat — 80-chat.js: a conversa (mensagens, fotos, mandar, parar, lista de conversas). Cada conversa fica guardada no aparelho. Vai para a IA: a memória + as últimas mensagens.
No app original ele tinha estas funções/partes: nova, abrirConversa, guardar, reduzir, anexar, pintarAnexos, htmlMsg, dedup, hora, pintar, mandar, responder, depois, ouvirEMandar, levarParaClaude, acao, pintarLista, cliqueLista.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 38 — `js/98-config.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/85-config.js`, 99 linhas)

```text
Crie js/98-config.js. Ele faz: Meu Chat — 85-config.js: ⚙️ chaves das IAs, modelo, busca, voz, instruções, tema.
No app original ele tinha estas funções/partes: opcoesVoz, pintar, clique, mudou, aplicarTema, abrir.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 39 — `js/98-cofre.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/87-cofre.js`, 89 linhas)

```text
Crie js/98-cofre.js. Ele faz: Meu Chat — 87-cofre.js: 🔐 Cofre de chaves. Mostra cada chave guardada (👁 ver, 📋 copiar) e leva SÓ as chaves para outro app/aparelho num arquivo trancado com senha — o mesmo arquivo do Mini SK (js/lib/cofre-arquivo.js).
No app original ele tinha estas funções/partes: todas, pintar, status, conteudo, baixar, trazer.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 40 — `js/98-backup.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/90-backup.js`, 44 linhas)

```text
Crie js/98-backup.js. Ele faz: Meu Chat — 90-backup.js: 💾 backup de tudo (conversas + memória + ajustes) e restaurar SEM APAGAR NADA.
No app original ele tinha estas funções/partes: gerar, baixar, restaurar.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 41 — `js/98-ponte-lab.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/95-ponte-lab.js`, 20 linhas)

```text
Crie js/98-ponte-lab.js. Ele faz: 🔬 Ponte com o Laboratório: quando o Meu Chat está DENTRO do Laboratório (aba 🤖 IA), o Laboratório pode mandar texto para a caixa de escrever (o plano do projeto, a memória, a comparação A × B). Só aceita mensagens da própria página (mesmo endereço).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 42 — `js/98-cofre-arquivo.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/lib/cofre-arquivo.js`, 61 linhas)

```text
Crie js/98-cofre-arquivo.js. Ele faz: 🔐 Arquivo de chaves do Maikon — o MESMO formato no Mini SK, no Meu Chat e no que vier depois. Guarda SÓ as chaves (IA, GitHub, Expo, pesquisa e "Minhas chaves"), trancadas com uma senha sua (AES-GCM 256 + PBKDF2 com 250 mil voltas — sem a senha, o arquivo não abre). Assim dá para levar as chaves de um app/aparelho para outro sem passar pelo WhatsApp.
No app original ele tinha estas funções/partes: b64, deB64, chaveDaSenha, normal, selar, abrir, contar, mascara.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 43 — `js/98-guia-maikon.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/js/lib/guia-maikon.js`, 94 linhas)

```text
Crie js/98-guia-maikon.js. Ele faz: 🧭 Guia das ferramentas do Maikon — o MESMO texto em todos os apps (Mini SK, Meu Chat…). A IA de cada app lê isto sozinha: assim ela já sabe o que ele tem, para que serve cada coisa, e quando é melhor mandar para outra ferramenta ou "levar para o Claude". Para atualizar: troque este arquivo nos apps (o Claude manda a versão nova junto).
No app original ele tinha estas funções/partes: resumoParaClaude, esconder.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 44 — `js/98-montar.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/montar.py`, 81 linhas)

```text
Crie js/98-montar.js. Ele faz: Monta ferramentas/*.js do Caça-Bug a partir dos HTML originais (sem mexer neles). Uso: python3 montar.py   (os originais ficam em /home/claude/cacabug-fontes e /home/claude).
No app original ele tinha estas funções/partes: fim_body, inserir_antes, libs_locais, importFiles.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 45 — `js/98-perito.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/perito.js`, 3 linhas)

```text
Crie js/98-perito.js. Ele faz: Ferramenta do Caça-Bug — gerada a partir do HTML original (não edite aqui; edite o original e rode montar.py).
No app original ele tinha estas funções/partes: EMBUTIDO, esc, latin1, deLatin1, juntar, utf8, decTexto, tamanhoTxt, sha256js, sha256, inflar, inflarZlib, mkData, dataPdf, dataExif, dataIso, difTxt, num.
Ele chamava estes endereços: https://nominatim.openstreetmap.org/search?format=json&limit=1&countrycodes=br&q=. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 46 — `js/98-projeto-lab.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/projeto-lab.js`, 3 linhas)

```text
Crie js/98-projeto-lab.js. Ele faz: Ferramenta do Caça-Bug — gerada a partir do HTML original (não edite aqui; edite o original e rode montar.py).
No app original ele tinha estas funções/partes: esc, tick, fmtSize, fmtDate, normPath, dirname, basename, extOf, joinPath, hex, inflate, mask, lineFinder, parseLenientJSON, langOf, sniff, zipEntries, parsePax.
Ele chamava estes endereços: https://api.anthropic.com/v1/messages, https://api.anthropic.com/v1/models?limit=100. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 47 — `js/98-triagem.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/triagem.js`, 3 linhas)

```text
Crie js/98-triagem.js. Ele faz: Ferramenta do Caça-Bug — gerada a partir do HTML original (não edite aqui; edite o original e rode montar.py).
No app original ele tinha estas funções/partes: renderLista, abrirConversa, conversaAtiva, renderMensagens, enviarMensagem, formatarHora, salvar, extOf, normPath, findPaths, compatible, sniffType, looksWindows, extForType, fnNames, computeSig, jaccard, speakerOf.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 48 — `js/98-zip.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/js/20-zip.js`, 120 linhas)

```text
Crie js/98-zip.js. Ele faz: Caça-Bug — 20-zip.js (o mesmo do Mini SK) Lê e cria arquivos .zip SEM biblioteca externa (funciona offline). Usa o descompactador que já vem no navegador (DecompressionStream).
No app original ele tinha estas funções/partes: CRC_TABLE, crc32, streamThrough, read, write.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 49 — `js/98-projeto.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/js/30-projeto.js`, 215 linhas)

```text
Crie js/98-projeto.js. Ele faz: Caça-Bug — 30-projeto.js Projetos: importar (.zip, arquivos soltos ou pasta), guardar no aparelho, escolher o projeto ativo e fazer o DIAGNÓSTICO RÁPIDO: - que tipo de projeto é (Replit, Vite/React, Expo, Capacitor, servidor, PWA);.
No app original ele tinha estas funções/partes: listar, pegar, entradasDe, guardar, escolher, apagar, arquivoZip, semExt, importarArquivos, texto, raizComum, mascara, examinarIndex, diagnostico, tem, consertarCaminhos.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 50 — `js/98-ferramentas.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/js/40-ferramentas.js`, 136 linhas)

```text
Crie js/98-ferramentas.js. Ele faz: Caça-Bug — 40-ferramentas.js Abre cada ferramenta (Cirurgião, Projeto Lab, Triagem, Perito…) DENTRO do app, sem mexer no jeito delas funcionarem: - entrega o projeto ativo automaticamente (não precisa importar de novo);.
No app original ele tinha estas funções/partes: REG, baixar, tenta, comKit, lista, porId, esperarHub, olha, criarFrame, noFrame, alimentar, abrir, abrirComparacao, guardarRelatorio, montarLista.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 51 — `js/98-organizar.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/js/45-organizar.js`, 54 linhas)

```text
Crie js/98-organizar.js. Ele faz: Caça-Bug — 45-organizar.js Aba 🗂️ Organizar: pega o projeto em uso (aquela pasta "embolada") e devolve tudo separado — usa js/lib/organizar-core.js.
No app original ele tinha estas funções/partes: montar, analisar, num, zipar.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 52 — `js/98-relatorios.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/js/50-relatorios.js`, 50 linhas)

```text
Crie js/98-relatorios.js. Ele faz: Caça-Bug — 50-relatorios.js 📋 Relatórios guardados: cada análise fica salva no aparelho, com data, ferramenta e projeto. Não some quando você sai da ferramenta. Abrir · copiar · baixar · mandar (Drive/WhatsApp) · apagar.
No app original ele tinha estas funções/partes: guardar, listar, nomeArq, cabecalho, montar, zipTodos.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 53 — `js/98-comparar.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/js/60-comparar.js`, 244 linhas)

```text
Crie js/98-comparar.js. Ele faz: Caça-Bug — 60-comparar.js ⚖️ Comparar versões: escolha 2 ou mais projetos guardados e veja - a tabela de RECURSOS por versão (IA, voz, PDF, Word, DJEN…) ✓ / — - arquivos: só numa, só na outra, mudaram, iguais.
No app original ele tinha estas funções/partes: raizComum, indice, difLinhas, soEm, comparar, textoRelatorio, bloco, montar, html, det, ligar, verDiferenca, mostra.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 54 — `js/98-ia.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/js/70-ia.js`, 78 linhas)

```text
Crie js/98-ia.js. Ele faz: Caça-Bug — 70-ia.js · 🤖 IA O MEU CHAT aqui dentro: as suas chaves (Gemini, Groq, OpenRouter…), o 🦙 Ollama sozinho quando estiver ligado (no PC ou no Termux), voz, internet e fotos. Os botões 📎 colocam na caixa do chat o DIAGNÓSTICO, o PLANO, um RELATÓRIO.
No app original ele tinha estas funções/partes: quadro, mandar, esconderChaves, colar, precisaProjeto, acao, escolher, pintar, montar.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 55 — `js/98-expo-core.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/js/lib/expo-core.js`, 192 linhas)

```text
Crie js/98-expo-core.js. Ele faz: expo-core.js — ☁️ Consertar um projeto EXPO para gerar APK pelo EAS Usado pelo Caça-Bug (Diagnóstico) e pelo Mini SK (painel ☁️ EAS). Junta o que os geradores antigos faziam separado (app.json, eas.json, autorizações, receita do GitHub) + limpeza da Replit, numa passada só.
No app original ele tinha estas funções/partes: json, raizDe, slugDe, ler, permissoes, tem, consertar, existe, tirarImg, limpa, base.
O original usava as bibliotecas fs: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 56 — `js/98-organizar-core.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/js/lib/organizar-core.js`, 347 linhas)

```text
Crie js/98-organizar-core.js. Ele é uma parte de logica do app.
No app original ele tinha estas funções/partes: base, dir, ext, norm, slug, chaveConteudo, hash, assuntoDe, incompleto, ehModuloES, sintaxe, conversaColada, tentarConsertar, resumo, cortar, add, analisar, relatorio.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 57 — `js/98-plano-core.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/js/lib/plano-core.js`, 171 linhas)

```text
Crie js/98-plano-core.js. Ele é uma parte de logica do app.
No app original ele tinha estas funções/partes: ext, uniq, normRota, arvore, andar, gerar, chave, dedup, temRota, tem, markdown, tab.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 58 — `js/98-ia.js` (era `client/public/ferramentas/mini-juridico/js/10-ia.js`, 207 linhas)

```text
Crie js/98-ia.js. Ele faz: Assistente Jurídico — 10-ia.js Fala com a IA. Principal: Google Gemini (chave grátis, AIza… ou AQ.…). Reserva: Groq (grátis, chave gsk_…) — se o Gemini der "limite", troca sozinho. O modelo antigo (gemini-1.5-flash) foi desligado pelo Google: era um dos.
No app original ele tinha estas funções/partes: cfg, salvar, sistemaBase, textoDeErro, gFetch, corpoGemini, gemini, groq, ollama, ollamaInfo, compat, claude, modelosOpenRouter, gerar, modelos.
Ele chamava estes endereços: https://api.anthropic.com/v1/messages, https://openrouter.ai/api/v1/models. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 59 — `js/98-voz.js` (era `client/public/ferramentas/mini-juridico/js/12-voz.js`, 167 linhas)

```text
Crie js/98-voz.js. Ele faz: Assistente Jurídico — 12-voz.js 🎤 Ditado (falar e virar texto) e 🔊 leitura em voz NATURAL. A voz é a do Gemini (gente de verdade, não robô) — usa a mesma chave grátis. Voz "de robô" do aparelho NUNCA é usada. No navegador Edge, as vozes.
No app original ele tinha estas funções/partes: noPC, cfg, audioFrancisco, francisco, limpar, pedacos, wav, audioGemini, parar, vozesNaturais, nat, falar, fim, ditar, botaoDitado.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 60 — `js/98-importar.js` (era `client/public/ferramentas/mini-juridico/js/15-importar.js`, 60 linhas)

```text
Crie js/98-importar.js. Ele faz: Assistente Jurídico — 15-importar.js Lê arquivos: PDF, Word (.docx), TXT, MD, RTF, HTML. PDF e Word usam bibliotecas que vêm da internet só na 1ª vez. Foto/escaneado (precisa de OCR): use a ferramenta 🧹 Limpador.
No app original ele tinha estas funções/partes: pdf, docx, rtf, htmlParaTexto, lerArquivo, escolher.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 61 — `js/98-internet.js` (era `client/public/ferramentas/mini-juridico/js/16-internet.js`, 51 linhas)

```text
Crie js/98-internet.js. Ele faz: Assistente Jurídico — 16-internet.js 🌐 Pesquisa na internet para QUALQUER IA (Ollama, Groq, Claude, OpenAI…). O Gemini pesquisa sozinho. As outras usam a SUA chave de busca (Serper, Tavily ou Brave, todas com uso grátis) e recebem os resultados junto.
No app original ele tinha estas funções/partes: cfg, buscar, lerLink, preparar.
Ele chamava estes endereços: https://google.serper.dev/search, https://api.tavily.com/search, https://api.search.brave.com/res/v1/web/search?count=8&country=BR&search_lang=pt-br&q=, https://r.jina.ai/. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 62 — `js/98-texto.js` (era `client/public/ferramentas/mini-juridico/js/18-texto.js`, 77 linhas)

```text
Crie js/98-texto.js. Ele faz: Assistente Jurídico — 18-texto.js Transforma o texto que a IA devolve (com ##, **negrito**, listas) em texto formatado de verdade — para mostrar na tela e para o Editor/Word.
No app original ele tinha estas funções/partes: inline, mdParaHtml, cel, htmlParaTexto, limparHtml, andar, textoParaHtml.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 63 — `js/98-processar.js` (era `client/public/ferramentas/mini-juridico/js/20-processar.js`, 128 linhas)

```text
Crie js/98-processar.js. Ele faz: Assistente Jurídico — 20-processar.js ⚡ Processar: cole/abra o texto do processo → escolha o que fazer → resultado formatado → Editor, Word, ouvir, salvar ou conversar sobre ele. As ações vieram do "Assistente Jurídico Pro" antigo (mesmos pedidos).
No app original ele tinha estas funções/partes: montar, pintarAcoes, conta, receber, executar, podar.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 64 — `js/98-drive.js` (era `client/public/ferramentas/mini-juridico/js/22-drive.js`, 87 linhas)

```text
Crie js/98-drive.js. Ele faz: Assistente Jurídico — 22-drive.js ☁️ GOOGLE DRIVE DIRETO: manda e busca arquivos na SUA conta do Drive, numa pasta "Assistente Jurídico", sem precisar do app do Drive. Precisa de um "ID do cliente" (Client ID) do Google — é de graça, faz uma.
No app original ele tinha estas funções/partes: cfg, salvar, configurado, conectar, api, pasta, enviar, listar, baixar.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 65 — `js/98-regras.js` (era `client/public/ferramentas/mini-juridico/js/25-regras.js`, 115 linhas)

```text
Crie js/98-regras.js. Ele faz: Assistente Jurídico — 25-regras.js 📜 O "cérebro" do seu escritório, que cresce com o tempo, SEM mexer no código: - Regras: como a IA deve escrever e processar (cole quantas quiser; liga/desliga). - Memória: o que a IA deve saber (dados do escritório, preferências, casos).
No app original ele tinha estas funções/partes: adicionarPacote, carregar, paraIA, montar, exportar, pintar, clique.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 66 — `js/98-editor.js` (era `client/public/ferramentas/mini-juridico/js/30-editor.js`, 133 linhas)

```text
Crie js/98-editor.js. Ele faz: Assistente Jurídico — 30-editor.js ✏️ Editor com formatação de verdade (folha A4, padrão ABNT): negrito, itálico, sublinhado, títulos, citação recuada, alinhamento, recuo da 1ª linha, listas, fonte e tamanho. Baixa em Word (.docx) de verdade.
No app original ele tinha estas funções/partes: montar, voltarSelecao, estilizar, marcarMudou, html, texto, nomeArquivo, paginaHtml, abrir, salvar, iaNaSelecao.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 67 — `js/98-docx.js` (era `client/public/ferramentas/mini-juridico/js/35-docx.js`, 154 linhas)

```text
Crie js/98-docx.js. Ele faz: Assistente Jurídico — 35-docx.js ⬇ Word de VERDADE (.docx), feito aqui no aparelho, sem internet. Folha A4, margens ABNT (3/3/2/2 cm), Times 12, espaçamento 1,5, recuo de 2,5 cm na 1ª linha, citação recuada 4 cm em 10 pt,.
No app original ele tinha estas funções/partes: tamanhoMeioPonto, run, runs, paragrafo, alinhamento, corpo, bloco, filhos, despeja, gerar, parTimbre, baixar.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 68 — `js/98-conversa.js` (era `client/public/ferramentas/mini-juridico/js/40-conversa.js`, 128 linhas)

```text
Crie js/98-conversa.js. Ele faz: Assistente Jurídico — 40-conversa.js 💬 Conversa com a IA sobre o caso — por texto ou por VOZ. 📎 Contexto: o documento do Editor, o texto do Processar ou um arquivo. 🔁 Modo voz: você fala → a IA responde em voz natural → escuta de novo.
No app original ele tinha estas funções/partes: nova, montar, definirContexto, pintarContexto, listar, pintar, guardar, enviar, escutar, alternarModoVoz, pintarModo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 69 — `js/98-documentos.js` (era `client/public/ferramentas/mini-juridico/js/50-documentos.js`, 80 linhas)

```text
Crie js/98-documentos.js. Ele faz: Assistente Jurídico — 50-documentos.js 📁 Documentos salvos no aparelho + 🕐 histórico do que a IA fez. Abrir no Editor, baixar em Word, mandar ao Drive, duplicar, apagar. 💾 Backup de tudo num arquivo só (e restaurar em outro aparelho).
No app original ele tinha estas funções/partes: nomeArq, montar, casa, pintar, item, acao, backup, restaurar.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 70 — `js/98-biblioteca.js` (era `client/public/ferramentas/mini-juridico/js/55-biblioteca.js`, 87 linhas)

```text
Crie js/98-biblioteca.js. Ele faz: Assistente Jurídico — 55-biblioteca.js 📐 Modelos (peças prontas com [CAMPOS]) e 📚 Ementas (jurisprudência que VOCÊ guarda — a IA só usa as que você marcar; nada inventado). 🪄 Preencher modelo com o caso: a IA completa os [CAMPOS] com o texto do ⚡ Processar.
No app original ele tinha estas funções/partes: montar, pintarModelos, pintarEmentas, acao.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 71 — `js/98-codigos.js` (era `client/public/ferramentas/mini-juridico/js/60-codigos.js`, 104 linhas)

```text
Crie js/98-codigos.js. Ele faz: Assistente Jurídico — 60-codigos.js 🧪 MEUS CÓDIGOS: playground que GUARDA. Para os seus códigos jurídicos (calculadoras, modelos em HTML, ferramentas antigas…). Cole ou importe (vários de uma vez, inclusive .zip), rode ao vivo.
No app original ele tinha estas funções/partes: humano, tipoDe, montar, carregar, pintar, abrir, modo, rodar, fechar.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 72 — `js/98-ferramentas.js` (era `client/public/ferramentas/mini-juridico/js/70-ferramentas.js`, 60 linhas)

```text
Crie js/98-ferramentas.js. Ele faz: Assistente Jurídico — 70-ferramentas.js 🧰 As ferramentas que já funcionam, cada uma no seu arquivo (ferramentas/), abertas aqui dentro. Ficam "vivas": trocar de aba não apaga o que estava sendo feito nelas.
No app original ele tinha estas funções/partes: montar, passarChave, abrir.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 73 — `js/98-config.js` (era `client/public/ferramentas/mini-juridico/js/80-config.js`, 194 linhas)

```text
Crie js/98-config.js. Ele faz: Assistente Jurídico — 80-config.js ⚙️ Chave da IA (Gemini grátis + Groq de reserva), voz, seus dados e regras do escritório (a IA segue sempre). Tudo fica só neste aparelho.
No app original ele tinha estas funções/partes: montar, pintarOutra, salvarO, pintarProv, salvarDr, preencherOl, olMsg, pintarCat, guardarChave, linkBusca, pintarVoz, guardarVoz.
Ele chamava estes endereços: kits/voz-francisco.py. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 74 — `js/98-voz-francisco.js` (era `client/public/ferramentas/mini-juridico/kits/voz-francisco.py`, 134 linhas)

```text
Crie js/98-voz-francisco.js. Ele faz: !/usr/bin/env python3 -*- coding: utf-8 -*-.
No app original ele tinha estas funções/partes: _listar, _falar, Voz, _cabecalhos, do_OPTIONS, _json, _pedido, do_GET, do_POST, _tratar, log_message.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 75 — `js/98-plano-b.js` (era `client/public/plano-b.js`, 250 linhas)

```text
Crie js/98-plano-b.js. Ele faz: 🧩 PLANO B do SK Jurídico (28/10) — feito pelo Mini SK / Claude. Quando o SERVIDOR do jurídico não responde (APK, PWA, abrir pelo index, ou o servidor desligou), a própria tela responde: • guarda tudo NO APARELHO (IndexedDB "sk-juridico-plano-b");.
No app original ele tinha estas funções/partes: banco, ler, gravar, json, uid, chaveGemini, sistema, ementasTexto, modeloDe, streamGemini, streamCompat, usaCompat, perguntaSimples, carregarPython, rodarCodigo, colecao, local, avisar.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 76 — `js/98-use-mobile.js` (era `client/src/hooks/use-mobile.tsx`, 20 linhas)

```text
Crie js/98-use-mobile.js. Ele é uma parte de logica do app.
No app original ele tinha estas funções/partes: useIsMobile, onChange.
O original usava as bibliotecas react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 77 — `js/98-use-toast.js` (era `client/src/hooks/use-toast.ts`, 192 linhas)

```text
Crie js/98-use-toast.js. Ele é uma parte de logica do app.
No app original ele tinha estas funções/partes: genId, addToRemoveQueue, dispatch, toast, update, dismiss, useToast.
O original usava as bibliotecas react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 78 — `js/98-chaves.js` (era `client/src/lib/chaves.ts`, 65 linhas)

```text
Crie js/98-chaves.js. Ele faz: 🔑 Chave própria: reconhece QUALQUER chave pelo começo dela (prefixo). Se um dia mudarem o começo das chaves (igual o Claude mudou), cadastre o novo prefixo na tela (🔑 → ✏️ Prefixos) — fica guardado no aparelho, sem mexer no código.
No app original ele tinha estas funções/partes: lerExtras, gravarExtras, extrasParaTexto, textoParaExtras, detectar, aplicarChave, listarModelos, migrar.
O original usava as bibliotecas @shared/modelos-ia: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Ele chamava estes endereços: https://generativelanguage.googleapis.com/v1beta/models?pageSize=200. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 79 — `js/98-legal-formatter.js` (era `client/src/lib/legal-formatter.ts`, 131 linhas)

```text
Crie js/98-legal-formatter.js. Ele faz: Converts AI-generated plain text (legal documents) to properly formatted HTML following ABNT standards for legal documents. BUG FIX #4 & #5: The original app set plain text directly into TipTap which would make it all one block. This function properly converts each paragraph.
No app original ele tinha estas funções/partes: properly, plainTextToLegalHtml, escapeHtml, StreamingLegalFormatter.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 80 — `js/98-queryclient.js` (era `client/src/lib/queryClient.ts`, 76 linhas)

```text
Crie js/98-queryclient.js. Ele é uma parte de logica do app.
No app original ele tinha estas funções/partes: resolveUrl, buscar, throwIfResNotOk, apiRequest.
O original usava as bibliotecas @tanstack/react-query: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 81 — `js/98-sync-storage.js` (era `client/src/lib/sync-storage.ts`, 271 linhas)

```text
Crie js/98-sync-storage.js. Ele faz: SyncStorage — Persistência local robusta Usa IndexedDB como armazenamento primário e localStorage como fallback. Garante que nenhum dado é perdido mesmo sem conexão.
No app original ele tinha estas funções/partes: openDb, initSyncStorage.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 82 — `js/98-utils.js` (era `client/src/lib/utils.ts`, 7 linhas)

```text
Crie js/98-utils.js. Ele é uma parte de logica do app.
O original usava as bibliotecas clsx, tailwind-merge: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 83 — `js/98-app.js` (era `client/src/App.tsx`, 181 linhas)

```text
Crie js/98-app.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: ErrorBoundary, PageLoader, Router, App.
Ele usa o que já foi criado em: js/98-queryclient.js (pelo APP).
O original usava as bibliotecas react, wouter, @tanstack/react-query, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Ele chamava estes endereços: /api/auth/check. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 84 — `js/98-drizzle-config.js` (era `drizzle.config.ts`, 9 linhas)

```text
Crie js/98-drizzle-config.js. Ele faz: Cria as tabelas no seu banco (Neon ou Supabase): coloque o endereço em DATABASE_URL e rode  npm run banco (ou só cole o endereço em Configurações → Banco de dados, dentro do app).
O original usava as bibliotecas drizzle-kit, fs: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 85 — `js/98-antigo-preload.js` (era `electron/antigo-preload.js`, 61 linhas)

```text
Crie js/98-antigo-preload.js. Ele faz: SK Jurídico — Preload Electron Expõe APIs seguras para o renderer via contextBridge.
O original usava as bibliotecas electron, path, os: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 86 — `js/98-main-antigo-1-7-0.js` (era `electron/main-antigo-1.7.0.js`, 335 linhas)

```text
Crie js/98-main-antigo-1-7-0.js. Ele faz: SK Jurídico IA — Electron Main Process Versão: 1.7.0 Inicia o backend Express e abre a janela do app. Funciona 100% offline — sem dependência de Replit ou internet (exceto para a IA).
No app original ele tinha estas funções/partes: getResourcePath, startApiServer, waitForApi, check, createWindow, buildMenu, showAbout, createTray.
O original usava as bibliotecas electron, electron-updater, path, child_process, http, fs: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 87 — `js/98-voz.js` (era `electron/voz.cjs`, 85 linhas)

```text
Crie js/98-voz.js. Ele faz: 🗣 voz.cjs — a voz Francisco GRÁTIS, já DENTRO do programa do PC (não precisa de Python). Liga sozinha junto com o programa, em http://127.0.0.1:7790 — o mesmo endereço do voz-francisco.py, então os apps (Meu Chat, Assistente Jurídico…) usam igualzinho: ⚙️ → Voz → 🗣 Francisco. Usa a voz do Microsoft Edge (pacote msedge-tts). Precisa de internet. Só aceita pedidos deste PC.
No app original ele tinha estas funções/partes: umAudio, falar, vozes, cabecalhos, json, ligar.
O original usava as bibliotecas http, msedge-tts: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 88 — `js/98-permissoes-android.js` (era `ferramentas/permissoes-android.cjs`, 27 linhas)

```text
Crie js/98-permissoes-android.js. Ele faz: 🔓 Coloca o KIT COMPLETO de autorizações no APK (o GitHub roda isto antes de montar). Ficam de fora só SMS, ligações e contatos: com elas o Play Protect bloqueia o APK.
O original usava as bibliotecas fs: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 89 — `js/98-voltar-android.js` (era `ferramentas/voltar-android.cjs`, 33 linhas)

```text
Crie js/98-voltar-android.js. Ele faz: ⬅ Botão VOLTAR do celular dentro do APK: volta a página DENTRO do app (como no navegador). Na primeira página, em vez de fechar e perder tudo, o app só vai para o fundo (continua do mesmo jeito quando você volta). O GitHub roda isto depois do "npx cap add android".
No app original ele tinha estas funções/partes: achar, MainActivity.
O original usava as bibliotecas fs, path: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 90 — `js/98-iniciar.js` (era `iniciar.mjs`, 32 linhas)

```text
Crie js/98-iniciar.js. Ele faz: ⚖️ npm run dev — liga o SK Jurídico inteiro com UM comando: o SERVIDOR (8080) e a TELA (5173), juntos. Abra http://localhost:5173 Sem banco, salva no arquivo sk-juridico-local-data.json (aqui na pasta).
No app original ele tinha estas funções/partes: ligar, escrever, responde, parar.
O original usava as bibliotecas child_process, http: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 91 — `js/98-modelos-ia.js` (era `shared/modelos-ia.ts`, 39 linhas)

```text
Crie js/98-modelos-ia.js. Ele faz: 🤖 Nomes dos modelos de IA num lugar só (15/11). Quando o Google ou a Anthropic mudarem os nomes, troque AQUI (ou na tela: 🔑 Chave própria → 🔄 Ver modelos). No servidor também dá para trocar sem mexer no código: arquivo dados/.env  →  GEMINI_RAPIDO=... / GEMINI_FORTE=... / CLAUDE_MODELO=.
No app original ele tinha estas funções/partes: detectarChave.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 92 — `js/98-vite-config.js` (era `vite.config.ts`, 43 linhas)

```text
Crie js/98-vite-config.js. Ele faz: ⚖️ SK Jurídico 1.7.1 (versão simplificada) — a TELA. npm run tela   → abre em http://localhost:5173 (as chamadas /api vão para o servidor na 8080) npm run build  → dist/public (servida pelo próprio servidor).
O original usava as bibliotecas vite, @vitejs/plugin-react, @tailwindcss/vite, path, vite-plugin-singlefile: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 93 — `js/98-cacador-erros.js` (era `server/cacador-erros.ts`, 62 linhas)

```text
Crie js/98-cacador-erros.js. Ele faz: 🐞 Caçador de erros — lado do SERVIDOR (só observa; não muda o funcionamento) - guarda os últimos erros do servidor (com a ROTA e o MOTIVO de verdade) - também grava em erros-servidor.log (na pasta de onde o servidor roda) - GET /api/_erros → a tela (botão 🐞) mostra junto com os erros dela.
No app original ele tinha estas funções/partes: esconder, texto, anotarErro, ligarCacador.
O original usava as bibliotecas async_hooks, fs, path, express: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
No original isto era SERVIDOR com as rotas GET /api/_erros, DELETE /api/_erros. Em HTML, troque por funções que guardam no aparelho (APP.guardar) ou que chamam a IA direto.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 94 — `js/98-file-storage.js` (era `server/file-storage.ts`, 328 linhas)

```text
Crie js/98-file-storage.js. Ele faz: SK Jurídico — FileStorage: armazenamento local em arquivo JSON Ativado automaticamente quando DATABASE_URL não está configurado ou quando ELECTRON_MODE=1 ou LOCAL_MODE=1. Persiste todos os dados em ./sk-juridico-local-data.json — sem PostgreSQL,.
No app original ele tinha estas funções/partes: getDataFilePath, FileStorage.
Ele usa o que já foi criado em: js/15-db.js (pelo APP).
O original usava as bibliotecas fs, path, crypto: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 95 — `js/98-gemini-ponte.js` (era `server/gemini-ponte.ts`, 140 linhas)

```text
Crie js/98-gemini-ponte.js. Ele faz: Ponte do Gemini — chave nova "AQ." (e a antiga "AIza"). O Google trocou o formato das chaves (2026): as novas começam com "AQ." e são RECUSADAS no caminho "compatível com OpenAI" (…/v1beta/openai/…) quando vão como "Authorization: Bearer". No caminho próprio do Gemini elas funcionam.
No app original ele tinha estas funções/partes: partes, corpoNativo, erroOpenAI, chat, pedaco, modelos.
Ele usa o que já foi criado em: js/98-modelos-ia.js (pelo APP).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 96 — `js/98-gemini-reserva.js` (era `server/gemini-reserva.ts`, 37 linhas)

```text
Crie js/98-gemini-reserva.js. Ele faz: 🛟 Reserva do Gemini (15/11): se o Google tirar um modelo do ar (erro 404 / NOT_FOUND), tenta o próximo nome da lista GEMINI_RESERVA e GUARDA o que funcionou para as próximas vezes. Assim o jurídico não para de funcionar quando o Google muda os nomes.
No app original ele tinha estas funções/partes: sumiu, comReserva.
Ele usa o que já foi criado em: js/98-modelos-ia.js (pelo APP).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 97 — `js/98-logger.js` (era `server/lib/logger.ts`, 21 linhas)

```text
Crie js/98-logger.js. Ele é uma parte de servidor do app.
O original usava as bibliotecas pino: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 98 — `js/98-server.js` (era `server/index.ts`, 20 linhas)

```text
Crie js/98-server.js. Ele é uma parte de servidor do app.
Ele usa o que já foi criado em: js/98-logger.js (pelo APP).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 99 — `js/98-local-config.js` (era `server/local-config.ts`, 176 linhas)

```text
Crie js/98-local-config.js. Ele é uma parte de servidor do app.
No app original ele tinha estas funções/partes: detectKeyProvider, readLocalConfig, writeLocalConfig, getLocalConfig, setLocalConfig, isConfigKey, applyLocalConfigToEnv.
O original usava as bibliotecas fs, path: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 100 — `js/98-jwt-auth.js` (era `server/middleware/jwt-auth.ts`, 64 linhas)

```text
Crie js/98-jwt-auth.js. Ele é uma parte de servidor do app.
No app original ele tinha estas funções/partes: getJwtSecret, signToken, verifyToken, extractToken, requireJwt, optionalJwt, requireAdmin.
O original usava as bibliotecas express, jsonwebtoken: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 101 — `js/98-ai.js` (era `server/routes/ai.ts`, 834 linhas)

```text
Crie js/98-ai.js. Ele é uma parte de servidor do app.
No app original ele tinha estas funções/partes: GoogleGenAI, sanitizeKey, autoDetectProvider, truncateChatHistory, geminiStreamWithKey, geminiStreamMessagesWithKey, openAiCompatStream, getGeminiCredentials, getUserGeminiKey.
Ele usa o que já foi criado em: js/98-modelos-ia.js, js/98-gemini-reserva.js (pelo APP).
O original usava as bibliotecas express, @google/genai, openai: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
No original isto era SERVIDOR com as rotas POST /ai/process, POST /ai/refine, POST /code-assistant, POST /voice-chat, POST /demo-key-test, POST /ai-usage-credit. Em HTML, troque por funções que guardam no aparelho (APP.guardar) ou que chamam a IA direto.
Ele chamava estes endereços: ${url.replace(/\/chat\/completions\/?$/, , https://api.perplexity.ai/chat/completions, ${cUrl.replace(/\/$/, , ${testUrl}/chat/completions. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 102 — `js/98-assinatura.js` (era `server/routes/assinatura.ts`, 276 linhas)

```text
Crie js/98-assinatura.js. Ele faz: Assinatura Digital — BirdID + VIDaaS + A1/A3 (ITI) BirdID é uma plataforma de certificado digital em nuvem do grupo Soluti. Documentação: https://birdid.com.br/desenvolvedores POST /api/assinatura/birdid/token        — Autoriza usuário BirdID (OAuth2).
No app original ele tinha estas funções/partes: getBirdIdConfig, getVidaasConfig, sha256.
Ele usa o que já foi criado em: js/15-db.js (pelo APP).
O original usava as bibliotecas express, crypto, drizzle-orm: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
No original isto era SERVIDOR com as rotas POST /assinatura/hash, POST /assinatura/birdid/authorize, POST /assinatura/birdid/token, GET /assinatura/birdid/certificado, POST /assinatura/birdid/assinar, POST /assinatura/vidaas/authorize, GET /assinatura/lista, POST /assinatura/verificar, GET /assinatura/config/status. Em HTML, troque por funções que guardam no aparelho (APP.guardar) ou que chamam a IA direto.
Ele chamava estes endereços: ${BIRDID_BASE}/oauth/token, ${BIRDID_BASE}/certificate, ${BIRDID_BASE}/sign/hash. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 103 — `js/98-auth-jwt.js` (era `server/routes/auth-jwt.ts`, 232 linhas)

```text
Crie js/98-auth-jwt.js. Ele faz: Auth JWT — Autenticação multi-usuário com JWT POST /api/auth/escritorio/registro — Cria escritório + admin POST /api/auth/escritorio/login   — Login com username/senha → JWT POST /api/auth/escritorio/usuario — Adiciona usuário ao escritório (admin only).
No app original ele tinha estas funções/partes: hashPassword, verifyPassword, sanitize.
Ele usa o que já foi criado em: js/15-db.js (pelo APP).
O original usava as bibliotecas express, crypto, util, drizzle-orm: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
No original isto era SERVIDOR com as rotas POST /auth/escritorio/registro, POST /auth/escritorio/login, POST /auth/escritorio/refresh, POST /auth/escritorio/logout, GET /auth/escritorio/perfil, PUT /auth/escritorio/perfil, GET /auth/escritorio/usuarios, POST /auth/escritorio/usuario, DELETE /auth/escritorio/usuario/:id, GET /auth/escritorio/check. Em HTML, troque por funções que guardam no aparelho (APP.guardar) ou que chamam a IA direto.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 104 — `js/98-colaborativo.js` (era `server/routes/colaborativo.ts`, 262 linhas)

```text
Crie js/98-colaborativo.js. Ele faz: SK Jurídico v1.6.0 — Modo Colaborativo (SSE + REST) Permite que múltiplos advogados editem o mesmo documento em tempo real. Usa Server-Sent Events (SSE) para push de atualizações sem WebSocket. Rotas:.
No app original ele tinha estas funções/partes: broadcast, roomToPublic.
O original usava as bibliotecas express, crypto: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
No original isto era SERVIDOR com as rotas GET /collab/rooms, POST /collab/rooms, GET /collab/rooms/:id, POST /collab/rooms/:id/join, POST /collab/rooms/:id/update, POST /collab/rooms/:id/cursor, GET /collab/rooms/:id/events, GET /collab/rooms/:id/history, DELETE /collab/rooms/:id/leave. Em HTML, troque por funções que guardam no aparelho (APP.guardar) ou que chamam a IA direto.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 105 — `js/98-compat.js` (era `server/routes/compat.ts`, 252 linhas)

```text
Crie js/98-compat.js. Ele faz: 🔧 compat.ts — rotas que a TELA do 1.7 chama e que o servidor do 1.7 não tinha (achadas pelo 🧭 Mapa de Rotas do Mini SK, 28/10). Trazidas da versão consertada que funcionava (Jurídico COMPLETO / Mini SK, 20/10). - /processos            → o Painel de Processos chama assim; o servidor só tinha.
No app original ele tinha estas funções/partes: lerLista, gravarLista, getDjenConfig, saveDjenConfig, gerarTokenJwt, obterToken, buscarPublicacoesDJEN, parseData, fmt, extrairDadosSessao, normalizarProcesso, dadosSimulados, addLog, salvarExec.
Ele usa o que já foi criado em: js/15-db.js (pelo APP).
O original usava as bibliotecas express, crypto, jsonwebtoken: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
No original isto era SERVIDOR com as rotas GET /processos, GET /processos/:id, POST /processos, PATCH /processos/:id, DELETE /processos/:id, GET /djen/config, PUT /djen/config, POST /djen/gerar-token, GET /djen/clientes, POST /djen/clientes, DELETE /djen/clientes/:id, GET /djen/publicacoes, GET /djen/execucoes, POST /djen/executar, POST /tramitacao/sync-publicacoes. Em HTML, troque por funções que guardam no aparelho (APP.guardar) ou que chamam a IA direto.
Ele chamava estes endereços: ${DJEN_URL}?pagina=${pagina}&itensPorPagina=20, ${TRAMITACAO_BASE}${ep}. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 106 — `js/98-crud.js` (era `server/routes/crud.ts`, 247 linhas)

```text
Crie js/98-crud.js. Ele é uma parte de servidor do app.
Ele usa o que já foi criado em: js/15-db.js (pelo APP).
O original usava as bibliotecas express: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
No original isto era SERVIDOR com as rotas GET /snippets, GET /snippets/:id, POST /snippets, PATCH /snippets/:id, DELETE /snippets/:id, GET /custom-actions, POST /custom-actions, PATCH /custom-actions/:id, DELETE /custom-actions/:id, GET /ementas, POST /ementas, PATCH /ementas/:id, DELETE /ementas/:id, GET /ai-history, POST /ai-history, DELETE /ai-history/:id, DELETE /ai-history, GET /prompt-templates, POST /prompt-templates, PATCH /prompt-templates/:id, DELETE /prompt-templates/:id, GET /doc-templates, POST /doc-templates, PATCH /doc-templates/:id, DELETE /doc-templates/:id, GET /processos-monitorados, POST /processos-monitorados, PATCH /processos-monitorados/:id, DELETE /processos-monitorados/:id, POST /share/parecer. Em HTML, troque por funções que guardam no aparelho (APP.guardar) ou que chamam a IA direto.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 107 — `js/98-drive-sync.js` (era `server/routes/drive-sync.ts`, 273 linhas)

```text
Crie js/98-drive-sync.js. Ele faz: Google Drive Sync — Sincronização completa de documentos POST /api/drive/upload           — Upload documento para Drive GET  /api/drive/listar           — Lista arquivos na pasta configurada GET  /api/drive/download/:fileId — Baixa conteúdo do arquivo.
No app original ele tinha estas funções/partes: getDriveConfig, refreshAccessToken, driveRequest.
Ele usa o que já foi criado em: js/15-db.js (pelo APP).
O original usava as bibliotecas express, crypto, drizzle-orm: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
No original isto era SERVIDOR com as rotas POST /drive/upload, GET /drive/listar, GET /drive/download/:fileId, DELETE /drive/arquivo/:fileId, POST /drive/sync/push, POST /drive/oauth/refresh, GET /drive/sync/status, GET /drive/config/status. Em HTML, troque por funções que guardam no aparelho (APP.guardar) ou que chamam a IA direto.
Ele chamava estes endereços: ${req.protocol}://${req.get(. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 108 — `js/98-extra.js` (era `server/routes/extra.ts`, 1150 linhas)

```text
Crie js/98-extra.js. Ele faz: Extra routes migrated from ZIP2/routes.ts Covers: JWT, DataJud queries, Corporativo, PDPJ, CNJ, code/run, previdenciario, pesquisa/oab, djen, export/word, export/word-with-template, doc-templates/upload-docx, tramitacao proxy, settings/:key.
No app original ele tinha estas funções/partes: detectTribunalFromNumber, formatPemKey, generatePdpjToken, pdpjFetch, tentar, parseInlineRuns, htmlToDocxParagraphs, substituiVariaveis, pad, tramFetch.
Ele usa o que já foi criado em: js/98-modelos-ia.js, js/98-gemini-reserva.js, js/15-db.js (pelo APP).
O original usava as bibliotecas express, jsonwebtoken, multer, mammoth, docx, child_process, fs, path, os, util, @google/genai, jsdom, adm-zip: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
No original isto era SERVIDOR com as rotas POST /jwt/generate, GET /jwt/status, GET /datajud/tribunais, POST /datajud/consulta, POST /datajud/consulta-oab, GET /corporativo/advogado/cpf/:cpf, GET /corporativo/advogado/oab/:uf/:inscricao, GET /corporativo/magistrados/:tribunal, GET /pdpj/status, POST /pdpj/test-connection, POST /pdpj/comunicacoes, POST /pdpj/representados, POST /pdpj/habilitacao, POST /pdpj/pessoa, POST /cnj/comunicacoes, POST /code/run, POST /previdenciario/extrair, GET /pesquisa/oab, GET /pesquisa/processo, GET /djen/config, POST /djen/gerar-token, POST /export/word, POST /template/vars/preview, GET /template/vars/lista, POST /export/word-with-template, POST /doc-templates/upload-docx, GET /tramitacao/test, GET /tramitacao/clientes, POST /tramitacao/clientes, GET /tramitacao/clientes/:id. Em HTML, troque por funções que guardam no aparelho (APP.guardar) ou que chamam a IA direto.
Ele chamava estes endereços: ${CORPORATIVO_BASE}/advogado/oab/${cpf}, ${CORPORATIVO_BASE}/advogado/oab/${uf.toUpperCase()}/${inscricao.replace(/\D/g, , ${CORPORATIVO_BASE}/magistrado?siglaTribunal=${tribunal}, ${prevUrl.replace(/\/$/, , https://api-publica.datajud.cnj.jus.br/${alias}/_search, https://api.dje.tjmg.jus.br/auth/login, ${TRAMITACAO_BASE}${path}. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 109 — `js/98-health.js` (era `server/routes/health.ts`, 11 linhas)

```text
Crie js/98-health.js. Ele é uma parte de servidor do app.
O original usava as bibliotecas express: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
No original isto era SERVIDOR com as rotas GET /healthz. Em HTML, troque por funções que guardam no aparelho (APP.guardar) ou que chamam a IA direto.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 110 — `js/98-routes.js` (era `server/routes/index.ts`, 41 linhas)

```text
Crie js/98-routes.js. Ele é uma parte de servidor do app.
O original usava as bibliotecas express: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 111 — `js/98-integracoes.js` (era `server/routes/integracoes.ts`, 504 linhas)

```text
Crie js/98-integracoes.js. Ele faz: Integrações com sistemas jurídicos externos: e-SAJ, PROJUDI, SEEU, Eproc, PJud, PDPJ, CNJ Unificado Cada sistema requer credenciais configuradas pelo usuário. As credenciais são armazenadas via storage.setSetting() — nunca em env vars.
O original usava as bibliotecas express: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
No original isto era SERVIDOR com as rotas GET /integracoes/status, POST /integracoes/credenciais, DELETE /integracoes/credenciais/:sistema, POST /integracoes/esaj/consulta, POST /integracoes/projudi/consulta, POST /integracoes/eproc/consulta, POST /integracoes/pjud/consulta, POST /settings/key-detect, GET /integracoes/sistemas, POST /integracoes/stf/buscar, POST /integracoes/stj/buscar, POST /integracoes/tjsp/processo, POST /integracoes/tst/buscar. Em HTML, troque por funções que guardam no aparelho (APP.guardar) ou que chamam a IA direto.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 112 — `js/98-jurisprudencia.js` (era `server/routes/jurisprudencia.ts`, 349 linhas)

```text
Crie js/98-jurisprudencia.js. Ele é uma parte de servidor do app.
Ele usa o que já foi criado em: js/98-modelos-ia.js, js/98-gemini-reserva.js (pelo APP).
O original usava as bibliotecas express, @google/genai, openai: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
No original isto era SERVIDOR com as rotas GET /jurisprudencia/tribunais, POST /jurisprudencia/buscar, POST /jurisprudencia/processo, POST /jurisprudencia/buscar-ia. Em HTML, troque por funções que guardam no aparelho (APP.guardar) ou que chamam a IA direto.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 113 — `js/98-ollama.js` (era `server/routes/ollama.ts`, 83 linhas)

```text
Crie js/98-ollama.js. Ele faz: 🦙 Ollama — IA grátis rodando no PRÓPRIO computador (ou no Termux do celular). O servidor do jurídico fala com ele em http://127.0.0.1:11434 (sem chave, sem internet). Rotas: GET  /api/ollama/status         → está ligado? quais modelos tem?.
No app original ele tinha estas funções/partes: comTempo, status.
O original usava as bibliotecas express, child_process, path: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
No original isto era SERVIDOR com as rotas GET /ollama/status, POST /ollama/ligar, POST /ollama/baixar. Em HTML, troque por funções que guardam no aparelho (APP.guardar) ou que chamam a IA direto.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 114 — `js/98-pje.js` (era `server/routes/pje.ts`, 211 linhas)

```text
Crie js/98-pje.js. Ele faz: PJe — Processo Judicial Eletrônico Consulta de processos via API pública e WebService SOAP GET /api/pje/consulta/:numero     — Consulta processo por número CNJ POST /api/pje/consulta            — Busca por parâmetros.
No app original ele tinha estas funções/partes: detectarTribunal, stateCode, trf, consultarDataJud.
O original usava as bibliotecas express: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
No original isto era SERVIDOR com as rotas GET /pje/consulta/:numero, POST /pje/consulta, GET /pje/movimentos/:numero, GET /pje/tribunais, GET /pje/config/status. Em HTML, troque por funções que guardam no aparelho (APP.guardar) ou que chamam a IA direto.
Ele chamava estes endereços: https://api-publica.datajud.cnj.jus.br/${index}/_search, ${endpoint.restUrl}/processos?numeroProcesso=${encodeURIComponent(numero)}. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 115 — `js/98-prazos.js` (era `server/routes/prazos.ts`, 234 linhas)

```text
Crie js/98-prazos.js. Ele faz: Prazos processuais + Push Notifications FCM GET    /api/prazos              — Lista prazos POST   /api/prazos              — Cria prazo PUT    /api/prazos/:id          — Atualiza prazo.
No app original ele tinha estas funções/partes: getFcmConfig, sendFcmNotification, sendFcmToAll, checkPrazosAndNotify.
Ele usa o que já foi criado em: js/15-db.js (pelo APP).
O original usava as bibliotecas express, drizzle-orm: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
No original isto era SERVIDOR com as rotas GET /prazos, GET /prazos/alertas, POST /prazos, PUT /prazos/:id, PUT /prazos/:id/status, DELETE /prazos/:id, POST /prazos/fcm/token, DELETE /prazos/fcm/token, POST /prazos/fcm/test. Em HTML, troque por funções que guardam no aparelho (APP.guardar) ou que chamam a IA direto.
Ele chamava estes endereços: https://fcm.googleapis.com/fcm/send. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 116 — `js/98-settings.js` (era `server/routes/settings.ts`, 603 linhas)

```text
Crie js/98-settings.js. Ele é uma parte de servidor do app.
No app original ele tinha estas funções/partes: sanitizeKey, flushBlock, isSensitive, maskValue, localCfg.
O original usava as bibliotecas express, child_process, util, fs, docx, pg: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
No original isto era SERVIDOR com as rotas GET /auth/check, POST /auth/login, POST /auth/logout, GET /settings/ai-config, PUT /settings/ai-config, GET /settings/system-status, PUT /settings/app-password, POST /settings/database-reconnect, GET /demo-key-status, GET /demo-key-config, POST /demo-key-config, GET /perplexity-key-status, POST /tts, POST /export/docx, GET /ai-usage-summary, POST /git-push, GET /settings/db-status, POST /settings/db-test, POST /settings/db-init, GET /settings/app-info, GET /settings/env-list, POST /settings/env-set, POST /settings/db-query, POST /settings/db-query-admin, GET /settings/db-describe/:table, POST /settings/drive-upload. Em HTML, troque por funções que guardam no aparelho (APP.guardar) ou que chamam a IA direto.
Ele chamava estes endereços: https://www.googleapis.com/upload/drive/v3/files?uploadType=multipart&fields=id,name,webViewLink. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 117 — `js/98-status.js` (era `server/routes/status.ts`, 196 linhas)

```text
Crie js/98-status.js. Ele faz: Status e Health Check Estendido GET /api/status           — Status completo de todos os serviços GET /api/health           — Health check simples (200 OK) GET /api/status/ia        — Status de todos os provedores de IA.
No app original ele tinha estas funções/partes: uptimeFormatted, checkProvider.
Ele usa o que já foi criado em: js/15-db.js (pelo APP).
O original usava as bibliotecas express, drizzle-orm: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
No original isto era SERVIDOR com as rotas GET /health, GET /status, GET /status/ia, GET /status/banco, GET /status/integracoes. Em HTML, troque por funções que guardam no aparelho (APP.guardar) ou que chamam a IA direto.
Ele chamava estes endereços: https://api-publica.datajud.cnj.jus.br/, https://apiv2.birdid.com.br/, https://www.googleapis.com/, https://fcm.googleapis.com/. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 118 — `js/98-upload.js` (era `server/routes/upload.ts`, 587 linhas)

```text
Crie js/98-upload.js. Ele é uma parte de servidor do app.
No app original ele tinha estas funções/partes: cleanHtml, extractRtf, extractOdt, extractEpub, ocrImageWithVision, extractTextFromPDF.
O original usava as bibliotecas express, multer, mammoth, path, html-entities, adm-zip, pdfjs-dist, url, module, tesseract.js, openai, fs, os, child_process, util: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
No original isto era SERVIDOR com as rotas POST /upload/extract-text, POST /extract-text, POST /import/url, POST /import-url, POST /upload/transcribe, POST /upload/ocr. Em HTML, troque por funções que guardam no aparelho (APP.guardar) ou que chamam a IA direto.
Ele chamava estes endereços: https://vision.googleapis.com/v1/images:annotate?key=${apiKey}. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 119 — `js/98-storage.js` (era `server/storage.ts`, 282 linhas)

```text
Crie js/98-storage.js. Ele é uma parte de servidor do app.
No app original ele tinha estas funções/partes: reconnectDb, DatabaseStorage, uid, MemoryStorage, checkDbAndInitStorage.
Ele usa o que já foi criado em: js/15-db.js (pelo APP).
O original usava as bibliotecas drizzle-orm, pg: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 120 — `js/98-client.js` (era `client/index.html`, 61 linhas)

```text
Crie js/98-client.js. Ele faz: SK Jurídico — Assistente IA.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 121 — `js/98-calculadora-sentenca.js` (era `client/public/ferramentas/calculadora-sentenca.html`, 514 linhas)

```text
Crie js/98-calculadora-sentenca.js. Ele faz: Calculadora da Sentença — Memória de cálculo.
No app original ele tinha estas funções/partes: num, brl, pct, ymDe, ymMais, ymLista, ymBR, dataBR, mesesEntre, esc, lerTela, porNaTela, salvar, carregar, mostrarCaixas, codigoJuros, pintarDados, periodo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 122 — `js/98-colador.js` (era `client/public/ferramentas/colador.html`, 797 linhas)

```text
Crie js/98-colador.js. Ele faz: Colador de Links — 🔗 Colador de Links.
No app original ele tinha estas funções/partes: uid, ler, gravar, nomeLista, nomeDe, pintar, fixar, tirar, mover, recarregar, pintarJanela, iniciar, montar, salvar, daLista, contar, pintarListas, caixaDe.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 123 — `js/98-meu-chat.js` (era `client/public/ferramentas/meu-chat/index.html`, 102 linhas)

```text
Crie js/98-meu-chat.js. Ele faz: Meu Chat.
Ele usa o que já foi criado em: js/35-base.js, js/40-banco.js, js/45-provedores.js, js/50-memoria.js, js/55-contextos.js, js/60-jeito.js, js/65-voz.js, js/70-internet.js, js/75-previa.js, js/80-texto.js, js/85-chat.js, js/94-cofre-arquivo.js, js/95-guia-maikon.js, js/90-config.js, js/91-cofre.js, js/92-backup.js, js/93-ponte-lab.js (pelo APP).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 124 — `js/98-meu-chat.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/ferramentas/meu-chat/index.html`, 90 linhas)

```text
Crie js/98-meu-chat.js. Ele faz: Meu Chat.
Ele usa o que já foi criado em: js/98-base.js, js/98-banco.js, js/98-provedores.js, js/98-memoria.js, js/98-voz.js, js/98-internet.js, js/98-previa.js, js/98-texto.js, js/98-chat.js, js/98-cofre-arquivo.js, js/98-guia-maikon.js, js/98-config.js, js/98-cofre.js, js/98-backup.js, js/98-ponte-lab.js (pelo APP).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 125 — `js/98-cacabug.js` (era `client/public/ferramentas/mini-juridico/ferramentas/cacabug/index.html`, 72 linhas)

```text
Crie js/98-cacabug.js. Ele faz: Caça-Bug.
Ele usa o que já foi criado em: js/98-zip.js, js/98-projeto.js, js/98-cirurgiao.js, js/98-projeto-lab.js, js/98-analisador-universal.js, js/98-triagem.js, js/98-gerador-eas.js, js/98-limpador.js, js/97-ai-code-studio.js, js/98-perito.js, js/98-ferramentas.js, js/98-relatorios.js, js/98-comparar.js, js/98-plano-core.js, js/98-expo-core.js, js/98-organizar-core.js, js/98-organizar.js, js/98-ia.js (pelo APP).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 126 — `js/98-calculadora-sentenca.js` (era `client/public/ferramentas/mini-juridico/ferramentas/calculadora-sentenca.html`, 514 linhas)

```text
Crie js/98-calculadora-sentenca.js. Ele faz: Calculadora da Sentença — Memória de cálculo.
No app original ele tinha estas funções/partes: num, brl, pct, ymDe, ymMais, ymLista, ymBR, dataBR, mesesEntre, esc, lerTela, porNaTela, salvar, carregar, mostrarCaixas, codigoJuros, pintarDados, periodo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 127 — `js/98-colador.js` (era `client/public/ferramentas/mini-juridico/ferramentas/colador.html`, 695 linhas)

```text
Crie js/98-colador.js. Ele faz: Colador de Links — 🔗 Colador de Links.
No app original ele tinha estas funções/partes: uid, ler, gravar, outra, nomeDe, pintar, fixar, tirar, mover, recarregar, pintarJanela, iniciar, montar, salvar, daLista, contar, pintarListas, quadro.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 128 — `js/98-colecionador.js` (era `client/public/ferramentas/mini-juridico/ferramentas/colecionador.html`, 1672 linhas)

```text
Crie js/98-colecionador.js. Ele faz: Colecionador de Comandos.
No app original ele tinha estas funções/partes: req, QR8bitByte, QRBitBuffer, QRPolynomial, QRRSBlock, QRCode, esc, semAcento, uid, toast, ler, salvar, copiar, adivinhar, desenharFiltros, desenhar, cartao, lembrete.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 129 — `js/98-comparador.js` (era `client/public/ferramentas/mini-juridico/ferramentas/comparador.html`, 389 linhas)

```text
Crie js/98-comparador.js. Ele faz: Comparador de Versões — ⚖️ Comparador de Versões.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 130 — `js/98-comunicacoes.js` (era `client/public/ferramentas/mini-juridico/ferramentas/comunicacoes.html`, 287 linhas)

```text
Crie js/98-comunicacoes.js. Ele faz: Comunicações Processuais — ⚖️ Comunicações Processuais.
No app original ele tinha estas funções/partes: esc, carregarDados, iso, periodo, limpar, fData, parse, chave, status, montarParams, buscar, render, baixar.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 131 — `js/98-extrator.js` (era `client/public/ferramentas/mini-juridico/ferramentas/extrator.html`, 265 linhas)

```text
Crie js/98-extrator.js. Ele faz: Extrator de Sites — 🛠️ Extrator de Sites.
No app original ele tinha estas funções/partes: esc, LEITOR, hist, salvarHist, renderHist, status, buscar, absoluto, analisar, addRec, extrair, realce, conteudoAba, mostrar, copiar, baixar, nomeBase, CRC.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 132 — `js/98-juntador.js` (era `client/public/ferramentas/mini-juridico/ferramentas/juntador.html`, 437 linhas)

```text
Crie js/98-juntador.js. Ele faz: Juntador de Arquivos — 🧩 Juntador de Arquivos.
No app original ele tinha estas funções/partes: esc, uid, toast, ext, lang, isTexto, bytesFmt, linhas, decode, pareceBinario, b64, unb64, inflate, lerZip, CRC, crc32, escreverZip, textoDocx.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 133 — `js/98-laboratorio.js` (era `client/public/ferramentas/mini-juridico/ferramentas/laboratorio.html`, 823 linhas)

```text
Crie js/98-laboratorio.js. Ele faz: Laboratório HTML — Advocacia Previdenciária.
No app original ele tinha estas funções/partes: separar, ler, cssDosAjustes, regra, completo, guardar, caminho, limpo, info, marcar, pagina, quemE, hex, transparente, num, montar, carregar, enviar.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 134 — `js/98-limpador.js` (era `client/public/ferramentas/mini-juridico/ferramentas/limpador.html`, 665 linhas)

```text
Crie js/98-limpador.js. Ele faz: Limpador de Processos — Limpador de Processos.
No app original ele tinha estas funções/partes: esc, fmt, linhasDaPagina, lerPdf, lerTxt, progresso, adicionar, regrasAtivas, minhasRegras, normLinha, acharRepetidas, limparPagina, processar, montarRegras, montarRepetidas, aplicar, faixas, verPagina.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 135 — `js/98-organizador.js` (era `client/public/ferramentas/mini-juridico/ferramentas/organizador.html`, 558 linhas)

```text
Crie js/98-organizador.js. Ele faz: Organizador de Documentos — 📑 Organizador de Documentos.
No app original ele tinha estas funções/partes: esc, tipoDe, compDe, numDe, moedaPorData, lerPdf, organizar, deTexto, moldeDe, bate, aplicar, camposUsados, status, tudo, renderLinhas, escolherRegra, renderRegras, fmtComp.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 136 — `js/98-perito.js` (era `client/public/ferramentas/mini-juridico/ferramentas/perito.html`, 1142 linhas)

```text
Crie js/98-perito.js. Ele faz: Perito de Metadados — Perito de Metadados.
No app original ele tinha estas funções/partes: EMBUTIDO, esc, latin1, deLatin1, juntar, utf8, decTexto, tamanhoTxt, sha256js, sha256, inflar, inflarZlib, mkData, dataPdf, dataExif, dataIso, difTxt, num.
Ele chamava estes endereços: https://nominatim.openstreetmap.org/search?format=json&limit=1&countrycodes=br&q=. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 137 — `js/98-verificador-citacoes.js` (era `client/public/ferramentas/mini-juridico/ferramentas/verificador-citacoes.html`, 256 linhas)

```text
Crie js/98-verificador-citacoes.js. Ele faz: Verificador de Citações.
No app original ele tinha estas funções/partes: esc, linksPara, numeroEstranho, cnjConfere, verificar, add, temLinkPerto, pintar, aviso, carregarScript, tenta, lerDocx, lerPdf, rodar.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 138 — `js/98-mini-juridico.js` (era `client/public/ferramentas/mini-juridico/index.html`, 67 linhas)

```text
Crie js/98-mini-juridico.js. Ele faz: Assistente Jurídico.
Ele usa o que já foi criado em: js/98-ia.js, js/98-voz.js, js/98-internet.js, js/98-drive.js, js/98-importar.js, js/98-texto.js, js/98-regras.js, js/98-processar.js, js/98-editor.js, js/98-docx.js, js/98-conversa.js, js/98-documentos.js, js/98-biblioteca.js, js/98-codigos.js, js/98-ferramentas.js, js/98-config.js (pelo APP).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 139 — `js/98-montador-universal.js` (era `client/public/ferramentas/montador-universal.html`, 952 linhas)

```text
Crie js/98-montador-universal.js. Ele faz: Montador Universal — 🧩 Montador Universal.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 140 — `js/98-verificador-citacoes.js` (era `client/public/ferramentas/verificador-citacoes.html`, 256 linhas)

```text
Crie js/98-verificador-citacoes.js. Ele faz: Verificador de Citações.
No app original ele tinha estas funções/partes: esc, linksPara, numeroEstranho, cnjConfere, verificar, add, temLinkPerto, pintar, aviso, carregarScript, tenta, lerDocx, lerPdf, rodar.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 141 — `js/98-ollama.js` (era `client/public/ollama.html`, 120 linhas)

```text
Crie js/98-ollama.js. Ele faz: 🦙 Ollama — SK Jurídico — 🦙 Ollama — IA grátis no seu aparelho.
No app original ele tinha estas funções/partes: chamar, emUso, pintar, ocupado, ver.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 142 — `js/98-chave-ajuda.js` (era `client/src/components/chave-ajuda.tsx`, 50 linhas)

```text
Crie js/98-chave-ajuda.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: ChaveAjuda, escolher, ver.
O original usava as bibliotecas react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 143 — `js/98-ollama-card.js` (era `client/src/components/ollama-card.tsx`, 127 linhas)

```text
Crie js/98-ollama-card.js. Ele faz: 🦙 Ollama — IA grátis no próprio computador (ou no Termux do celular), sem chave e sem internet. Liga, mostra os modelos, baixa um modelo leve e põe o jurídico para usar ele ("Chave Própria").
No app original ele tinha estas funções/partes: chamar, OllamaCard, ver, ligar, baixar, usar, voltarGemini.
O original usava as bibliotecas react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 144 — `js/98-pwa-install.js` (era `client/src/components/pwa-install.tsx`, 72 linhas)

```text
Crie js/98-pwa-install.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: PwaInstallBanner, handler, handleInstall, handleDismiss.
O original usava as bibliotecas react, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 145 — `js/98-theme-provider.js` (era `client/src/components/theme-provider.tsx`, 47 linhas)

```text
Crie js/98-theme-provider.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: ThemeProvider, toggleTheme, useTheme.
O original usava as bibliotecas react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 146 — `js/98-theme-toggle.js` (era `client/src/components/theme-toggle.tsx`, 19 linhas)

```text
Crie js/98-theme-toggle.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: ThemeToggle.
O original usava as bibliotecas lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 147 — `js/98-tiptap-editor.js` (era `client/src/components/tiptap-editor.tsx`, 416 linhas)

```text
Crie js/98-tiptap-editor.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: parseExtraStyles, TipTapEditor.
O original usava as bibliotecas @tiptap/react, @tiptap/starter-kit, @tiptap/extension-paragraph, @tiptap/extension-heading, @tiptap/extension-text-align, @tiptap/extension-text-style, @tiptap/extension-color, @tiptap/extension-underline, @tiptap/extension-highlight, @tiptap/extension-link, @tiptap/extension-table, @tiptap/extension-table-row, @tiptap/extension-table-cell, @tiptap/extension-table-header, react, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 148 — `js/98-accordion.js` (era `client/src/components/ui/accordion.tsx`, 56 linhas)

```text
Crie js/98-accordion.js. Ele é uma parte de tela do app.
O original usava as bibliotecas react, @radix-ui/react-accordion, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 149 — `js/98-alert-dialog.js` (era `client/src/components/ui/alert-dialog.tsx`, 140 linhas)

```text
Crie js/98-alert-dialog.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: AlertDialogHeader, AlertDialogFooter.
O original usava as bibliotecas react, @radix-ui/react-alert-dialog: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 150 — `js/98-alert.js` (era `client/src/components/ui/alert.tsx`, 60 linhas)

```text
Crie js/98-alert.js. Ele é uma parte de tela do app.
O original usava as bibliotecas react, class-variance-authority: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 151 — `js/98-aspect-ratio.js` (era `client/src/components/ui/aspect-ratio.tsx`, 6 linhas)

```text
Crie js/98-aspect-ratio.js. Ele é uma parte de tela do app.
O original usava as bibliotecas @radix-ui/react-aspect-ratio: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 152 — `js/98-avatar.js` (era `client/src/components/ui/avatar.tsx`, 51 linhas)

```text
Crie js/98-avatar.js. Ele é uma parte de tela do app.
O original usava as bibliotecas react, @radix-ui/react-avatar: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 153 — `js/98-badge.js` (era `client/src/components/ui/badge.tsx`, 38 linhas)

```text
Crie js/98-badge.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: Badge.
O original usava as bibliotecas react, class-variance-authority: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 154 — `js/98-breadcrumb.js` (era `client/src/components/ui/breadcrumb.tsx`, 116 linhas)

```text
Crie js/98-breadcrumb.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: BreadcrumbSeparator, BreadcrumbEllipsis.
O original usava as bibliotecas react, @radix-ui/react-slot, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 155 — `js/98-button-group.js` (era `client/src/components/ui/button-group.tsx`, 84 linhas)

```text
Crie js/98-button-group.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: ButtonGroup, ButtonGroupText, ButtonGroupSeparator.
O original usava as bibliotecas @radix-ui/react-slot, class-variance-authority: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 156 — `js/98-button.js` (era `client/src/components/ui/button.tsx`, 59 linhas)

```text
Crie js/98-button.js. Ele é uma parte de tela do app.
O original usava as bibliotecas react, @radix-ui/react-slot, class-variance-authority: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 157 — `js/98-calendar.js` (era `client/src/components/ui/calendar.tsx`, 214 linhas)

```text
Crie js/98-calendar.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: Calendar, CalendarDayButton.
O original usava as bibliotecas react, lucide-react, react-day-picker: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 158 — `js/98-card.js` (era `client/src/components/ui/card.tsx`, 77 linhas)

```text
Crie js/98-card.js. Ele é uma parte de tela do app.
O original usava as bibliotecas react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 159 — `js/98-carousel.js` (era `client/src/components/ui/carousel.tsx`, 261 linhas)

```text
Crie js/98-carousel.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: useCarousel.
O original usava as bibliotecas react, embla-carousel-react, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 160 — `js/98-chart.js` (era `client/src/components/ui/chart.tsx`, 368 linhas)

```text
Crie js/98-chart.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: useChart, ChartStyle, getPayloadConfigFromPayload.
O original usava as bibliotecas react, recharts: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 161 — `js/98-checkbox.js` (era `client/src/components/ui/checkbox.tsx`, 29 linhas)

```text
Crie js/98-checkbox.js. Ele é uma parte de tela do app.
O original usava as bibliotecas react, @radix-ui/react-checkbox, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 162 — `js/98-collapsible.js` (era `client/src/components/ui/collapsible.tsx`, 12 linhas)

```text
Crie js/98-collapsible.js. Ele é uma parte de tela do app.
O original usava as bibliotecas @radix-ui/react-collapsible: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 163 — `js/98-command.js` (era `client/src/components/ui/command.tsx`, 154 linhas)

```text
Crie js/98-command.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: CommandDialog, CommandShortcut.
O original usava as bibliotecas react, @radix-ui/react-dialog, cmdk, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 164 — `js/98-context-menu.js` (era `client/src/components/ui/context-menu.tsx`, 199 linhas)

```text
Crie js/98-context-menu.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: ContextMenuShortcut.
O original usava as bibliotecas react, @radix-ui/react-context-menu, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 165 — `js/98-dialog.js` (era `client/src/components/ui/dialog.tsx`, 121 linhas)

```text
Crie js/98-dialog.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: DialogHeader, DialogFooter.
O original usava as bibliotecas react, @radix-ui/react-dialog, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 166 — `js/98-drawer.js` (era `client/src/components/ui/drawer.tsx`, 117 linhas)

```text
Crie js/98-drawer.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: Drawer, DrawerHeader, DrawerFooter.
O original usava as bibliotecas react, vaul: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 167 — `js/98-dropdown-menu.js` (era `client/src/components/ui/dropdown-menu.tsx`, 202 linhas)

```text
Crie js/98-dropdown-menu.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: DropdownMenuShortcut.
O original usava as bibliotecas react, @radix-ui/react-dropdown-menu, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 168 — `js/98-empty.js` (era `client/src/components/ui/empty.tsx`, 105 linhas)

```text
Crie js/98-empty.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: Empty, EmptyHeader, EmptyMedia, EmptyTitle, EmptyDescription, EmptyContent.
O original usava as bibliotecas class-variance-authority: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 169 — `js/98-field.js` (era `client/src/components/ui/field.tsx`, 245 linhas)

```text
Crie js/98-field.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: FieldSet, FieldLegend, FieldGroup, Field, FieldContent, FieldLabel, FieldTitle, FieldDescription, FieldSeparator, FieldError.
O original usava as bibliotecas react, class-variance-authority: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 170 — `js/98-form.js` (era `client/src/components/ui/form.tsx`, 177 linhas)

```text
Crie js/98-form.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: useFormField.
O original usava as bibliotecas react, @radix-ui/react-label, @radix-ui/react-slot, react-hook-form: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 171 — `js/98-hover-card.js` (era `client/src/components/ui/hover-card.tsx`, 28 linhas)

```text
Crie js/98-hover-card.js. Ele é uma parte de tela do app.
O original usava as bibliotecas react, @radix-ui/react-hover-card: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 172 — `js/98-input-group.js` (era `client/src/components/ui/input-group.tsx`, 169 linhas)

```text
Crie js/98-input-group.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: InputGroup, InputGroupAddon, InputGroupButton, InputGroupText, InputGroupInput, InputGroupTextarea.
O original usava as bibliotecas react, class-variance-authority: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 173 — `js/98-input-otp.js` (era `client/src/components/ui/input-otp.tsx`, 70 linhas)

```text
Crie js/98-input-otp.js. Ele é uma parte de tela do app.
O original usava as bibliotecas react, input-otp, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 174 — `js/98-input.js` (era `client/src/components/ui/input.tsx`, 23 linhas)

```text
Crie js/98-input.js. Ele é uma parte de tela do app.
O original usava as bibliotecas react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 175 — `js/98-item.js` (era `client/src/components/ui/item.tsx`, 194 linhas)

```text
Crie js/98-item.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: ItemGroup, ItemSeparator, Item, ItemMedia, ItemContent, ItemTitle, ItemDescription, ItemActions, ItemHeader, ItemFooter.
O original usava as bibliotecas react, @radix-ui/react-slot, class-variance-authority: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 176 — `js/98-kbd.js` (era `client/src/components/ui/kbd.tsx`, 29 linhas)

```text
Crie js/98-kbd.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: Kbd, KbdGroup.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 177 — `js/98-label.js` (era `client/src/components/ui/label.tsx`, 27 linhas)

```text
Crie js/98-label.js. Ele é uma parte de tela do app.
O original usava as bibliotecas react, @radix-ui/react-label, class-variance-authority: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 178 — `js/98-menubar.js` (era `client/src/components/ui/menubar.tsx`, 255 linhas)

```text
Crie js/98-menubar.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: MenubarMenu, MenubarGroup, MenubarPortal, MenubarRadioGroup, MenubarSub, MenubarShortcut.
O original usava as bibliotecas react, @radix-ui/react-menubar, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 179 — `js/98-navigation-menu.js` (era `client/src/components/ui/navigation-menu.tsx`, 129 linhas)

```text
Crie js/98-navigation-menu.js. Ele é uma parte de tela do app.
O original usava as bibliotecas react, @radix-ui/react-navigation-menu, class-variance-authority, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 180 — `js/98-pagination.js` (era `client/src/components/ui/pagination.tsx`, 118 linhas)

```text
Crie js/98-pagination.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: Pagination, PaginationLink, PaginationPrevious, PaginationNext, PaginationEllipsis.
O original usava as bibliotecas react, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 181 — `js/98-popover.js` (era `client/src/components/ui/popover.tsx`, 32 linhas)

```text
Crie js/98-popover.js. Ele é uma parte de tela do app.
O original usava as bibliotecas react, @radix-ui/react-popover: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 182 — `js/98-progress.js` (era `client/src/components/ui/progress.tsx`, 29 linhas)

```text
Crie js/98-progress.js. Ele é uma parte de tela do app.
O original usava as bibliotecas react, @radix-ui/react-progress: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 183 — `js/98-radio-group.js` (era `client/src/components/ui/radio-group.tsx`, 43 linhas)

```text
Crie js/98-radio-group.js. Ele é uma parte de tela do app.
O original usava as bibliotecas react, @radix-ui/react-radio-group, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 184 — `js/98-resizable.js` (era `client/src/components/ui/resizable.tsx`, 46 linhas)

```text
Crie js/98-resizable.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: ResizablePanelGroup, ResizableHandle.
O original usava as bibliotecas lucide-react, react-resizable-panels: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 185 — `js/98-scroll-area.js` (era `client/src/components/ui/scroll-area.tsx`, 47 linhas)

```text
Crie js/98-scroll-area.js. Ele é uma parte de tela do app.
O original usava as bibliotecas react, @radix-ui/react-scroll-area: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 186 — `js/98-select.js` (era `client/src/components/ui/select.tsx`, 160 linhas)

```text
Crie js/98-select.js. Ele é uma parte de tela do app.
O original usava as bibliotecas react, @radix-ui/react-select, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 187 — `js/98-separator.js` (era `client/src/components/ui/separator.tsx`, 30 linhas)

```text
Crie js/98-separator.js. Ele é uma parte de tela do app.
O original usava as bibliotecas react, @radix-ui/react-separator: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 188 — `js/98-sheet.js` (era `client/src/components/ui/sheet.tsx`, 141 linhas)

```text
Crie js/98-sheet.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: SheetHeader, SheetFooter.
O original usava as bibliotecas react, @radix-ui/react-dialog, class-variance-authority, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 189 — `js/98-sidebar.js` (era `client/src/components/ui/sidebar.tsx`, 728 linhas)

```text
Crie js/98-sidebar.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: useSidebar, SidebarProvider, handleKeyDown, Sidebar, SidebarTrigger, SidebarRail, SidebarInset, SidebarInput, SidebarHeader, SidebarFooter, SidebarSeparator, SidebarContent, SidebarGroup, SidebarGroupLabel, SidebarGroupAction, SidebarGroupContent, SidebarMenu, SidebarMenuItem.
O original usava as bibliotecas react, @radix-ui/react-slot, class-variance-authority, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 190 — `js/98-skeleton.js` (era `client/src/components/ui/skeleton.tsx`, 16 linhas)

```text
Crie js/98-skeleton.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: Skeleton.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 191 — `js/98-slider.js` (era `client/src/components/ui/slider.tsx`, 27 linhas)

```text
Crie js/98-slider.js. Ele é uma parte de tela do app.
O original usava as bibliotecas react, @radix-ui/react-slider: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 192 — `js/98-sonner.js` (era `client/src/components/ui/sonner.tsx`, 32 linhas)

```text
Crie js/98-sonner.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: Toaster.
O original usava as bibliotecas next-themes, sonner: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 193 — `js/98-spinner.js` (era `client/src/components/ui/spinner.tsx`, 17 linhas)

```text
Crie js/98-spinner.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: Spinner.
O original usava as bibliotecas lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 194 — `js/98-switch.js` (era `client/src/components/ui/switch.tsx`, 28 linhas)

```text
Crie js/98-switch.js. Ele é uma parte de tela do app.
O original usava as bibliotecas react, @radix-ui/react-switch: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 195 — `js/98-table.js` (era `client/src/components/ui/table.tsx`, 121 linhas)

```text
Crie js/98-table.js. Ele é uma parte de tela do app.
O original usava as bibliotecas react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 196 — `js/98-tabs.js` (era `client/src/components/ui/tabs.tsx`, 54 linhas)

```text
Crie js/98-tabs.js. Ele é uma parte de tela do app.
O original usava as bibliotecas react, @radix-ui/react-tabs: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 197 — `js/98-textarea.js` (era `client/src/components/ui/textarea.tsx`, 23 linhas)

```text
Crie js/98-textarea.js. Ele é uma parte de tela do app.
O original usava as bibliotecas react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 198 — `js/98-toast.js` (era `client/src/components/ui/toast.tsx`, 128 linhas)

```text
Crie js/98-toast.js. Ele é uma parte de tela do app.
O original usava as bibliotecas react, @radix-ui/react-toast, class-variance-authority, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 199 — `js/98-toaster.js` (era `client/src/components/ui/toaster.tsx`, 34 linhas)

```text
Crie js/98-toaster.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: Toaster.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 200 — `js/98-toggle-group.js` (era `client/src/components/ui/toggle-group.tsx`, 62 linhas)

```text
Crie js/98-toggle-group.js. Ele é uma parte de tela do app.
O original usava as bibliotecas react, @radix-ui/react-toggle-group, class-variance-authority: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 201 — `js/98-toggle.js` (era `client/src/components/ui/toggle.tsx`, 44 linhas)

```text
Crie js/98-toggle.js. Ele é uma parte de tela do app.
O original usava as bibliotecas react, @radix-ui/react-toggle, class-variance-authority: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 202 — `js/98-tooltip.js` (era `client/src/components/ui/tooltip.tsx`, 33 linhas)

```text
Crie js/98-tooltip.js. Ele é uma parte de tela do app.
O original usava as bibliotecas react, @radix-ui/react-tooltip: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 203 — `js/98-admin.js` (era `client/src/pages/admin.tsx`, 384 linhas)

```text
Crie js/98-admin.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: AdminPage, loadAll, loadEnv, handleSetEnv, handleRunQuery, formatUptime.
O original usava as bibliotecas react, wouter, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Ele chamava estes endereços: ${API}/settings/app-info, ${API}/settings/db-status, ${API}/settings/env-list, ${API}/settings/env-set, ${API}/settings/db-query. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 204 — `js/98-assinatura.js` (era `client/src/pages/assinatura.tsx`, 361 linhas)

```text
Crie js/98-assinatura.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: AssinaturaPage, handleGerarHash, handleAutorizarBirdId, handleAssinarBirdId, handleCarregarLista, handleVerificar, copyToClipboard.
O original usava as bibliotecas react, wouter, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Ele chamava estes endereços: ${API}/assinatura/config/status, ${API}/assinatura/hash, ${API}/assinatura/birdid/authorize, ${API}/assinatura/birdid/assinar, ${API}/assinatura/lista, ${API}/assinatura/verificar. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 205 — `js/98-auditoria-financeira.js` (era `client/src/pages/auditoria-financeira.tsx`, 25 linhas)

```text
Crie js/98-auditoria-financeira.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: AuditoriaFinanceira.
O original usava as bibliotecas wouter, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 206 — `js/98-codigo.js` (era `client/src/pages/codigo.tsx`, 990 linhas)

```text
Crie js/98-codigo.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: detectProvider, CodeBlock, doCopy, RenderText, RenderContent, CodeAssistant, applyKey, saveCurrentKey, loadKey, removeKey, stopGeneration, clearHistory, exportConversation, handleImport, copyMessage, copyTextOnly.
O original usava as bibliotecas react, lucide-react, wouter: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Ele chamava estes endereços: /api/tts, /api/code-assistant. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 207 — `js/98-colaborativo.js` (era `client/src/pages/colaborativo.tsx`, 450 linhas)

```text
Crie js/98-colaborativo.js. Ele faz: SK Jurídico v1.6.0 — Modo Colaborativo Múltiplos advogados editam o mesmo documento em tempo real via SSE + REST.
No app original ele tinha estas funções/partes: ColaborativoPage, createRoom, joinRoom, connectSSE, leaveRoom, handleDocChange, copiarLinkSala, copiarIdSala, joinById.
O original usava as bibliotecas react, wouter, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Ele chamava estes endereços: ${API}/collab/rooms, ${API}/collab/rooms/${roomId}/join, ${API}/collab/rooms/${currentRoom.id}/leave, ${API}/collab/rooms/${currentRoom.id}/update, ${API}/collab/rooms/${joinId.trim()}, ${API}/collab/rooms/${salaId}. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 208 — `js/98-comparador-juridico.js` (era `client/src/pages/comparador-juridico.tsx`, 25 linhas)

```text
Crie js/98-comparador-juridico.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: ComparadorJuridico.
O original usava as bibliotecas wouter, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 209 — `js/98-comunicacoes-cnj.js` (era `client/src/pages/comunicacoes-cnj.tsx`, 403 linhas)

```text
Crie js/98-comunicacoes-cnj.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: parseItem, ComunicacoesCnj, buscar, toggleExpand, formatDate, cleanTexto.
O original usava as bibliotecas react, wouter, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Ele chamava estes endereços: https://comunicaapi.pje.jus.br/api/v1/comunicacao?${params.toString()}, /api/cnj/comunicacoes. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 210 — `js/98-configuracoes.js` (era `client/src/pages/configuracoes.tsx`, 1586 linhas)

```text
Crie js/98-configuracoes.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: Configuracoes, toggleShow, setField, handleSave, handleTestKey, handleDetectKey, handleTestDb, handleLoadTables, handleRunQuery, handleSavePassword, handleSaveServerUrl, handlePingServer, handleLoadEnvVars, handleAdminQuery, formatUptime, StatusBadge, KeyField.
O original usava as bibliotecas react, wouter, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Ele chamava estes endereços: ${API}/settings/ai-config, ${API}/settings/system-status, ${API}/settings/db-status, ${API}/settings/app-info, ${API}/integracoes/status, ${API}/settings/env-set, ${API}/demo-key-test, ${API}/settings/key-detect, ${API}/settings/db-test, ${API}/settings/db-init, ${API}/settings/db-query, ${API}/settings/app-password, ${base}/api/settings/app-info, ${API}/settings/env-list, ${API}/settings/db-query-admin. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 211 — `js/98-consulta-corporativo.js` (era `client/src/pages/consulta-corporativo.tsx`, 479 linhas)

```text
Crie js/98-consulta-corporativo.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: ConsultaCorporativo, formatCpf, searchAdvogado, searchMagistrados, copyToClipboard, formatAdvText.
O original usava as bibliotecas react, wouter, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Ele chamava estes endereços: /api/corporativo/advogado/cpf/${cpfClean}, /api/corporativo/advogado/oab/${oabUf}/${num}, /api/corporativo/magistrados/${magTribunal}. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 212 — `js/98-consulta-pdpj.js` (era `client/src/pages/consulta-pdpj.tsx`, 671 linhas)

```text
Crie js/98-consulta-pdpj.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: ConsultaPdpj, formatCpf, baseBody, testConnection, fetchComunicacoes, fetchRepresentados, checkHabilitacao, fetchPessoa, copyJson.
O original usava as bibliotecas react, wouter, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Ele chamava estes endereços: /api/pdpj/status, /api/pdpj/test-connection, /api/pdpj/comunicacoes, /api/pdpj/representados, /api/pdpj/habilitacao, /api/pdpj/pessoa. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 213 — `js/98-consulta-processual.js` (era `client/src/pages/consulta-processual.tsx`, 656 linhas)

```text
Crie js/98-consulta-processual.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: formatDate, formatDateShort, formatProcessoNumber, ConsultaProcessual.
O original usava as bibliotecas react, wouter, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Ele chamava estes endereços: /api/datajud/consulta, /api/datajud/consulta-oab. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 214 — `js/98-ementas.js` (era `client/src/pages/ementas.tsx`, 152 linhas)

```text
Crie js/98-ementas.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: Ementas, openNew, openEdit, handleSubmit.
O original usava as bibliotecas react, wouter, @tanstack/react-query, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Ele chamava estes endereços: ${API}/ementas, ${API}/ementas/${id}. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 215 — `js/98-escritorio.js` (era `client/src/pages/escritorio.tsx`, 359 linhas)

```text
Crie js/98-escritorio.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: EscritorioPage, authHeaders, checkAuth, loadPerfil, loadUsuarios, handleLogin, handleRegistro, handleLogout, handleSalvarPerfil, handleNovoUsuario, handleDesativarUsuario.
O original usava as bibliotecas react, wouter, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Ele chamava estes endereços: ${API}/auth/escritorio/check, ${API}/auth/escritorio/perfil, ${API}/auth/escritorio/usuarios, ${API}/auth/escritorio/login, ${API}/auth/escritorio/registro, ${API}/auth/escritorio/usuario, ${API}/auth/escritorio/usuario/${id}. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 216 — `js/98-ferramentas.js` (era `client/src/pages/ferramentas.tsx`, 66 linhas)

```text
Crie js/98-ferramentas.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: base, Topo, FerramentasLista, FerramentaAberta.
O original usava as bibliotecas wouter, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 217 — `js/98-filtrador.js` (era `client/src/pages/filtrador.tsx`, 732 linhas)

```text
Crie js/98-filtrador.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: saveLS, loadLS, cleanMarkdownNoise, splitParagraphs, normalizeForCompare, makeShingles, signature, jaccard, parseLines, buildRegexList, applyBanRules, applyCaptureRules, filterText, escapeHtml, download, FiltradorJuridico, walk, exportTxt.
O original usava as bibliotecas react, wouter, lucide-react, mammoth, pdfjs-dist: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 218 — `js/98-historico.js` (era `client/src/pages/historico.tsx`, 137 linhas)

```text
Crie js/98-historico.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: Historico, formatDate.
O original usava as bibliotecas react, wouter, @tanstack/react-query, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Ele chamava estes endereços: ${API}/ai-history, ${API}/ai-history/${id}. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 219 — `js/98-jurisprudencia.js` (era `client/src/pages/jurisprudencia.tsx`, 3837 linhas)

```text
Crie js/98-jurisprudencia.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: Jurisprudencia, updateFormat, handler, resetPromptTplForm, openNewPromptTpl, openEditPromptTpl, savePromptTpl, copyPromptTplToClipboard, resetDocTplForm, openNewDocTpl, openEditDocTpl, saveDocTpl, handleDocxTemplateUpload, loadFromHistory, resetModelForm, openNewModel, openEditModel, saveModel.
O original usava as bibliotecas react, wouter, @tanstack/react-query, @shared/schema, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Ele chamava estes endereços: /api/tts, /api/doc-templates/upload-docx, /api/export/word-with-template, /api/jurisprudencia/buscar, /api/import/url, /api/upload/extract-text, /api/upload/transcribe, /api/ai/process, /api/ai/refine. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 220 — `js/98-legal-assistant.js` (era `client/src/pages/legal-assistant.tsx`, 5420 linhas)

```text
Crie js/98-legal-assistant.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: LegalAssistant, updateFormat, handler, iniciarDitado, refreshDemoKeyStatus, startMic, resetPromptTplForm, openNewPromptTpl, openEditPromptTpl, savePromptTpl, copyPromptTplToClipboard, resetDocTplForm, openNewDocTpl, openEditDocTpl, saveDocTpl, handleDocxTemplateUpload, loadFromHistory, resetModelForm.
O original usava as bibliotecas react, wouter, @tanstack/react-query, @shared/schema, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Ele chamava estes endereços: /api/demo-key-status, /api/demo-key-config, /api/tts, /api/voice-chat, /api/doc-templates/upload-docx, /api/export/word-with-template, /api/jurisprudencia/buscar, /api/code-assistant, /api/import/url, /api/upload/extract-text, /api/upload/transcribe, /api/ai/process, /api/ai/refine, /api/settings/drive-upload, /api/ai-usage-summary, /api/ai-usage-credit, /api/demo-key-test. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 221 — `js/98-login.js` (era `client/src/pages/login.tsx`, 105 linhas)

```text
Crie js/98-login.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: LoginPage, handleSubmit.
O original usava as bibliotecas react, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Ele chamava estes endereços: /api/auth/login. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 222 — `js/98-not-found.js` (era `client/src/pages/not-found.tsx`, 33 linhas)

```text
Crie js/98-not-found.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: NotFound.
O original usava as bibliotecas lucide-react, wouter: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 223 — `js/98-painel-processos.js` (era `client/src/pages/painel-processos.tsx`, 758 linhas)

```text
Crie js/98-painel-processos.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: formatProcessoNumber, formatDate, formatDateTime, detectTribunal, PainelProcessos, searchByOab, addFromOabResult, addAllFromOab, addProcesso, refreshProcesso, toggleExpand, saveApelido, toggleStatus, copyAllData.
O original usava as bibliotecas react, @tanstack/react-query, wouter, @shared/schema, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Ele chamava estes endereços: /api/datajud/consulta-oab, /api/datajud/consulta. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 224 — `js/98-pje.js` (era `client/src/pages/pje.tsx`, 292 linhas)

```text
Crie js/98-pje.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: PjePage, handleBuscarNumero, handleBuscarPartes, handleCarregarMovimentos, formatDate.
O original usava as bibliotecas react, wouter, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Ele chamava estes endereços: ${API}/pje/tribunais, ${API}/pje/config/status, ${API}/pje/consulta, ${API}/pje/movimentos/${encodeURIComponent(num)}. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 225 — `js/98-playground.js` (era `client/src/pages/playground.tsx`, 1505 linhas)

```text
Crie js/98-playground.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: lerLocais, gravarLocais, ehLocal, App, mostrarStatus, handleFile, processarDados, get, copiarWord, salvarLocal, excluir, Field, testarAPI, detectMode, preprocessJSX, Playground, runCodeWithAI, getContentForMode.
O original usava as bibliotecas react, wouter, lucide-react, @tanstack/react-query, @shared/schema: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Ele chamava estes endereços: /api/code/run. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 226 — `js/98-prazos.js` (era `client/src/pages/prazos.tsx`, 392 linhas)

```text
Crie js/98-prazos.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: diasRestantes, formatDate, PrazosPage, load, handleSolicitarNotificacoes, handleRegistrarFcm, handleTestarNotificacao, openNew, openEdit, handleSave, handleDelete, handleStatus.
O original usava as bibliotecas react, wouter, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Ele chamava estes endereços: ${API}/prazos, ${API}/prazos/fcm/token, ${API}/prazos/fcm/test, ${API}/prazos/${id}, ${API}/prazos/${id}/status. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 227 — `js/98-previdenciario.js` (era `client/src/pages/previdenciario.tsx`, 770 linhas)

```text
Crie js/98-previdenciario.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: naturezaLabel, naturezaBadge, parseValorBR, fmtBR, extrairTextoPdf, extrairTextoOrdenado, parsearDtcCtc, UploadZone, SectionCard, InfoRow, PrevidenciarioPage, processarCnisOuCarta, processarDtcCtc, set, exportarCsv, exportarJson.
O original usava as bibliotecas react, wouter, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 228 — `js/98-robo-djen.js` (era `client/src/pages/robo-djen.tsx`, 1054 linhas)

```text
Crie js/98-robo-djen.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: RoboDjenPage, gerarToken, copiarToken, buscarOAB, buscarProcesso.
O original usava as bibliotecas react, @tanstack/react-query, wouter, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Ele chamava estes endereços: /api/djen/config, /api/djen/gerar-token, /api/pesquisa/oab?${params}, /api/pesquisa/processo?${params}. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 229 — `js/98-status.js` (era `client/src/pages/status.tsx`, 259 linhas)

```text
Crie js/98-status.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: StatusBadge, ConfigBadge, StatusPage, load.
O original usava as bibliotecas react, wouter, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Ele chamava estes endereços: ${API}/status, ${API}/status/integracoes, ${API}/status/banco. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 230 — `js/98-templates-juridicos.js` (era `client/src/pages/templates-juridicos.tsx`, 1108 linhas)

```text
Crie js/98-templates-juridicos.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: TemplatesJuridicosPage, selecionarTemplate, copiarTemplate, usarNoEditor, salvarDocTemplate.
O original usava as bibliotecas react, wouter, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Ele chamava estes endereços: /api/doc-templates. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 231 — `js/98-token-generator.js` (era `client/src/pages/token-generator.tsx`, 450 linhas)

```text
Crie js/98-token-generator.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: TokenGenerator, formatCpf, generateToken, copyToClipboard.
O original usava as bibliotecas react, wouter, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Ele chamava estes endereços: /api/jwt/status, /api/jwt/generate. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 232 — `js/98-tramitacao.js` (era `client/src/pages/tramitacao.tsx`, 830 linhas)

```text
Crie js/98-tramitacao.js. Ele é uma parte de tela do app.
No app original ele tinha estas funções/partes: fmt, fmtPhone, TramitacaoPage, handleTestConnection.
O original usava as bibliotecas react, @tanstack/react-query, wouter, lucide-react: em HTML puro, use a versão de CDN (ou faça sem ela, se for simples).
Ele chamava estes endereços: /api/tramitacao/test, /api/tramitacao/clientes?page=${clientePage}&per_page=20, /api/tramitacao/clientes/${selectedCliente.id}, /api/tramitacao/usuarios. Em HTML, ligue cada um à função equivalente do módulo certo.
Registre com APP.registrar({ nome, icone, abrir }). Devolva só o arquivo completo.
```

### Passo 233 — `js/99-app.js` e conferir

```text
Crie js/99-app.js: ele olha APP.modulos e monta o menu/abas com um botão para cada módulo. Depois, me mande o index.html atualizado com todos os <script src="js/…"> na ordem certa: js/00-core.js, js/10-schema.js, js/15-db.js, js/20-build-server.js, js/25-capacitor-config.js, js/30-cacador-erros.js, js/35-base.js, js/40-banco.js, js/45-provedores.js, js/50-memoria.js, js/55-contextos.js, js/60-jeito.js, js/65-voz.js, js/70-internet.js, js/75-previa.js, js/80-texto.js, js/85-chat.js, js/90-config.js, js/91-cofre.js, js/92-backup.js, js/93-ponte-lab.js, js/94-cofre-arquivo.js, js/95-guia-maikon.js, js/96-voz-francisco.js, js/97-ai-code-studio.js, js/98-analisador-universal.js, js/98-cirurgiao.js, js/98-gerador-eas.js, js/98-limpador.js, js/98-base.js, js/98-banco.js, js/98-provedores.js, js/98-memoria.js, js/98-voz.js, js/98-internet.js, js/98-previa.js, js/98-texto.js, js/98-chat.js, js/98-config.js, js/98-cofre.js, js/98-backup.js, js/98-ponte-lab.js, js/98-cofre-arquivo.js, js/98-guia-maikon.js, js/98-montar.js, js/98-perito.js, js/98-projeto-lab.js, js/98-triagem.js, js/98-zip.js, js/98-projeto.js, js/98-ferramentas.js, js/98-organizar.js, js/98-relatorios.js, js/98-comparar.js, js/98-ia.js, js/98-expo-core.js, js/98-organizar-core.js, js/98-plano-core.js, js/98-ia.js, js/98-voz.js, js/98-importar.js, js/98-internet.js, js/98-texto.js, js/98-processar.js, js/98-drive.js, js/98-regras.js, js/98-editor.js, js/98-docx.js, js/98-conversa.js, js/98-documentos.js, js/98-biblioteca.js, js/98-codigos.js, js/98-ferramentas.js, js/98-config.js, js/98-voz-francisco.js, js/98-plano-b.js, js/98-use-mobile.js, js/98-use-toast.js, js/98-chaves.js, js/98-legal-formatter.js, js/98-queryclient.js, js/98-sync-storage.js, js/98-utils.js, js/98-app.js, js/98-drizzle-config.js, js/98-antigo-preload.js, js/98-main-antigo-1-7-0.js, js/98-voz.js, js/98-permissoes-android.js, js/98-voltar-android.js, js/98-iniciar.js, js/98-modelos-ia.js, js/98-vite-config.js, js/98-cacador-erros.js, js/98-file-storage.js, js/98-gemini-ponte.js, js/98-gemini-reserva.js, js/98-logger.js, js/98-server.js, js/98-local-config.js, js/98-jwt-auth.js, js/98-ai.js, js/98-assinatura.js, js/98-auth-jwt.js, js/98-colaborativo.js, js/98-compat.js, js/98-crud.js, js/98-drive-sync.js, js/98-extra.js, js/98-health.js, js/98-routes.js, js/98-integracoes.js, js/98-jurisprudencia.js, js/98-ollama.js, js/98-pje.js, js/98-prazos.js, js/98-settings.js, js/98-status.js, js/98-upload.js, js/98-storage.js, js/98-client.js, js/98-calculadora-sentenca.js, js/98-colador.js, js/98-meu-chat.js, js/98-meu-chat.js, js/98-cacabug.js, js/98-calculadora-sentenca.js, js/98-colador.js, js/98-colecionador.js, js/98-comparador.js, js/98-comunicacoes.js, js/98-extrator.js, js/98-juntador.js, js/98-laboratorio.js, js/98-limpador.js, js/98-organizador.js, js/98-perito.js, js/98-verificador-citacoes.js, js/98-mini-juridico.js, js/98-montador-universal.js, js/98-verificador-citacoes.js, js/98-ollama.js, js/98-chave-ajuda.js, js/98-ollama-card.js, js/98-pwa-install.js, js/98-theme-provider.js, js/98-theme-toggle.js, js/98-tiptap-editor.js, js/98-accordion.js, js/98-alert-dialog.js, js/98-alert.js, js/98-aspect-ratio.js, js/98-avatar.js, js/98-badge.js, js/98-breadcrumb.js, js/98-button-group.js, js/98-button.js, js/98-calendar.js, js/98-card.js, js/98-carousel.js, js/98-chart.js, js/98-checkbox.js, js/98-collapsible.js, js/98-command.js, js/98-context-menu.js, js/98-dialog.js, js/98-drawer.js, js/98-dropdown-menu.js, js/98-empty.js, js/98-field.js, js/98-form.js, js/98-hover-card.js, js/98-input-group.js, js/98-input-otp.js, js/98-input.js, js/98-item.js, js/98-kbd.js, js/98-label.js, js/98-menubar.js, js/98-navigation-menu.js, js/98-pagination.js, js/98-popover.js, js/98-progress.js, js/98-radio-group.js, js/98-resizable.js, js/98-scroll-area.js, js/98-select.js, js/98-separator.js, js/98-sheet.js, js/98-sidebar.js, js/98-skeleton.js, js/98-slider.js, js/98-sonner.js, js/98-spinner.js, js/98-switch.js, js/98-table.js, js/98-tabs.js, js/98-textarea.js, js/98-toast.js, js/98-toaster.js, js/98-toggle-group.js, js/98-toggle.js, js/98-tooltip.js, js/98-admin.js, js/98-assinatura.js, js/98-auditoria-financeira.js, js/98-codigo.js, js/98-colaborativo.js, js/98-comparador-juridico.js, js/98-comunicacoes-cnj.js, js/98-configuracoes.js, js/98-consulta-corporativo.js, js/98-consulta-pdpj.js, js/98-consulta-processual.js, js/98-ementas.js, js/98-escritorio.js, js/98-ferramentas.js, js/98-filtrador.js, js/98-historico.js, js/98-jurisprudencia.js, js/98-legal-assistant.js, js/98-login.js, js/98-not-found.js, js/98-painel-processos.js, js/98-pje.js, js/98-playground.js, js/98-prazos.js, js/98-previdenciario.js, js/98-robo-djen.js, js/98-status.js, js/98-templates-juridicos.js, js/98-token-generator.js, js/98-tramitacao.js, js/99-app.js.
```

## 5. Conferir no final

- [ ] Abrir o index.html na prévia: aparece a tela sem erro (▤ console vazio)?
- [ ] Cada botão abre a sua parte?
- [ ] Fechar e abrir de novo: os dados continuam?
- [ ] Nada com "replit", "REPL_", "@workspace" no código (🏗️ Preparar confere).
- [ ] 📱 PWA → deixar instalável; 📦 APK ou 🖥️ .exe.
