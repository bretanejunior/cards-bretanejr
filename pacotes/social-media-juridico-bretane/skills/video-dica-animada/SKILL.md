---
name: video-dica-animada
description: Use para criar a "dica rápida" em vídeo vertical (Reels, TikTok, Shorts, Kwai) do escritório Bretane Júnior, sem rosto, com animações de texto na identidade do escritório, trilha original (padrão "seriado", estilo abertura de seriado jurídico; também "tribunal", "animada", "calma" ou "nenhuma") e, se houver, a narração gravada por ele sincronizada às cenas. Aciona com dica animada, vídeo de dica, reels animado, vídeo sem rosto, colocar minha voz no vídeo, trilha de fundo, música do vídeo.
---

# Dica rápida animada

Scripts em `scripts/` (cópia de `ferramentas/` do repositório `bretanejunior/cards-bretanejr`): `video_animado.py` (animações + trilha + voz), `video_dica.py` (cenas e fontes), `trilha.py` (trilhas originais), `marca.py` (símbolo oficial da coluna com B e J).
Requisitos: Python 3, `pip install playwright numpy pillow` (Chromium do Playwright), ffmpeg. As fontes (Playfair Display, Montserrat, Cinzel) são baixadas do raw.githubusercontent.com na primeira execução.

## Passos
1. Tema: do que está viralizando no nicho jurídico na semana (pesquise e anote links) e das lições de `modelos/aprendizados.md`. Confira cada afirmação jurídica em fonte oficial.
2. Escreva `videos/dicas/Vnn.json`: `id`, `area`, `gancho` (pergunta, até 12 palavras), `subgancho` opcional, `cenas` (2 a 4, título até 5 palavras e texto até 30), `base_legal`, `cta`; opcional `estilo_musica` ("tribunal" padrão, "animada", "calma").
3. Texto de narração (fala corrida das cenas, 25–40 s, ~166 palavras/min no ritmo dele; fecho "Salve e mande para quem precisa saber. Até a próxima!"), no tom do perfil de voz.
4. Rode `python3 scripts/video_animado.py videos/dicas/Vnn.json` (2–3 min). Confira 5 quadros com ffmpeg + leitura da imagem.
5. Quando chegar o áudio dele: salve `Vnn_narracao.<ext>`, ache o início de cada cena pelas pausas (`ffmpeg -af silencedetect=noise=-30dB:d=0.3`, e mais fino onde precisar), grave `"narracao"` e `"tempos"` no JSON e gere de novo (a trilha abaixa sozinha sob a voz). Confira volume (`volumedetect`).

## Regras
- Música: só as trilhas originais geradas por `trilha.py` ou faixa com licença comprovada que ele enviar (`"musica": "arquivo"`). Nunca músicas comerciais (temas de série, sucessos) dentro do arquivo; no TikTok/Kwai ele pode escolher um som licenciado do próprio app.
- Voz: só áudio gravado por ele (ou gerado por ele numa ferramenta de voz dele). Nunca sintetizar a voz dele por conta própria.
- Conteúdo educativo (Provimento 205/2021 da OAB), sem promessa, preço, casos ou dados de clientes (LGPD). Passe pelo agente `revisor-oab-lgpd`.
