# Vídeos semanais — Bretane Júnior

Dois vídeos por semana, além do card diário de feed (que continua igual):

| Dia | Horário (Aracaju) | O quê | Quem faz |
| --- | --- | --- | --- |
| Terça | 19h00 | **Dica rápida animada** (modelo 3), 25–40 s, sem rosto | Claude gera e publica |
| Quinta | 19h00 | **Vídeo gravado pelo Dr. Bretane** (modelo 1), 30–60 s, sobre o mesmo tema da dica de terça, aprofundando | Roteiro chega na segunda; ele grava e envia até quarta à noite; Claude edita e publica |

- `dicas/Vnn.json` → `python3 ferramentas/video_dica.py videos/dicas/Vnn.json` gera `Vnn.mp4` e `Vnn_capa.jpg`.
- `roteiros/Rnn.md` → roteiro do vídeo gravado; o vídeo editado vai em `gravados/Rnn.mp4`.
- `espiao/ESPaaaa-mm-dd.md` → pesquisa semanal do espião de mercado (skill agencia-12-agentes, agente 03): temas do momento e vídeos que mais viralizam na área, por modelo (sem rosto × falando para a câmera). Tema, formato da dica e tipo do vídeo gravado saem daqui.
- `controle_videos.csv` (separador `;`, UTF-8 com BOM): id;tipo;data_prevista;titulo;status;publicado_em.
- Redes (regra dele desde 31/12/2026): só o Instagram Reels sai automático (é a única conta conectada no Windsor.ai). Facebook, YouTube Shorts, TikTok e Kwai são manuais: o arquivo e a legenda são enviados ao Dr. Bretane. Threads e X não recebem vídeo.
- Regras: Provimento 205/2021 da OAB e LGPD — só conteúdo educativo, sem promessa de resultado, sem valores, sem casos, nomes ou processos de clientes, sem depoimentos de clientes.
