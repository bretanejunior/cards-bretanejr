# Vídeos semanais — Bretane Júnior

Dois vídeos por semana, além do card diário de feed (que continua igual):

| Dia | Horário (Aracaju) | O quê | Quem faz |
| --- | --- | --- | --- |
| Terça | 19h00 | **Dica rápida animada** (modelo 3), 25–40 s, sem rosto | Claude gera e publica |
| Quinta | 19h00 | **Vídeo gravado pelo Dr. Bretane** (modelo 1), 30–60 s | Roteiro chega na segunda; ele grava e envia até quarta à noite; Claude edita e publica |

- `dicas/Vnn.json` → `python3 ferramentas/video_dica.py videos/dicas/Vnn.json` gera `Vnn.mp4` e `Vnn_capa.jpg`.
- `roteiros/Rnn.md` → roteiro do vídeo gravado; o vídeo editado vai em `gravados/Rnn.mp4`.
- `controle_videos.csv` (separador `;`, UTF-8 com BOM): id;tipo;data_prevista;titulo;status;publicado_em.
- Redes: Facebook (automático), Instagram Reels e YouTube Shorts (automáticos quando conectados no Windsor.ai), TikTok e Kwai (manuais: o arquivo e a legenda são enviados ao Dr. Bretane).
- Regras: Provimento 205/2021 da OAB e LGPD — só conteúdo educativo, sem promessa de resultado, sem valores, sem casos, nomes ou processos de clientes, sem depoimentos de clientes.
