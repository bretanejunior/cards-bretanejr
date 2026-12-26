# -*- coding: utf-8 -*-
"""Dica rápida ANIMADA com trilha e, se houver, narração (voz do Dr. Bretane).

Uso: python3 video_animado.py ../videos/dicas/V01.json
Saída: ../videos/dicas/V01.mp4 e V01_capa.jpg

Campos extras opcionais no JSON (além dos de video_dica.py):
  "narracao": "V01_narracao.m4a"   áudio gravado por ele (mesma pasta do JSON)
  "tempos": [0, 4.2, 11.0, 18.5, 26.0]  início de cada cena na narração (s); sem isso,
            as cenas são distribuídas pela duração da narração conforme o tamanho do texto.
  "musica": "trilha.wav"           trilha própria; sem isso, gera uma trilha original (trilha.py).
  "estilo_musica": "seriado" (padrão: tema próprio de abertura de seriado jurídico, rock-blues com palmas, pisadas e guitarra suja, 122 BPM),
            "tribunal" (groove blues com swing, 108 BPM),
            "animada" (pop/house leve, 120 BPM), "calma" (lo-fi, 88 BPM) ou "nenhuma" (só a voz).
"""
import asyncio, json, os, re, subprocess, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import video_dica as vd
import trilha

FPS = 30
ANIM = """<style>
@keyframes up{from{opacity:0;transform:translateY(60px)}to{opacity:1;transform:none}}
@keyframes fade{from{opacity:0}to{opacity:1}}
@keyframes grow{from{width:0}to{width:150px}}
@keyframes pop{0%{opacity:0;transform:scale(.6)}70%{opacity:1;transform:scale(1.06)}100%{transform:scale(1)}}
@keyframes drift{from{transform:scale(1) translate(0,0)}to{transform:scale(1.12) translate(-30px,-40px)}}
@keyframes bar{from{width:0}to{width:100%}}
.bg{position:absolute;inset:-80px;z-index:0;animation:drift var(--d) linear both}
.f>*:not(.bg){position:relative;z-index:1}
.top{animation:fade .6s ease-out both}
h1,h2{animation:up .7s cubic-bezier(.2,.8,.2,1) both;animation-delay:.25s}
.num{animation:pop .6s ease-out both;animation-delay:.1s}
.gl{animation:grow .8s ease-out both;animation-delay:.9s}
.sub{animation:up .7s ease-out both;animation-delay:1.1s}
.w{display:inline-block;opacity:0;animation:up .45s ease-out both}
.base,.rod,.disc{animation:fade .8s ease-out both;animation-delay:1.2s}
.prog{position:absolute;left:0;top:0;height:10px;background:#C9A46A;z-index:5;animation:bar var(--d) linear both}
.glow{position:absolute;width:900px;height:900px;border-radius:50%;background:radial-gradient(circle,rgba(201,164,106,.18),transparent 65%);right:-300px;bottom:-200px}
</style>"""

JS = """(cfg)=>{const t0=cfg.t0||0.9;let i=0;
document.querySelectorAll('.txt').forEach(el=>{const ws=el.innerText.split(/\\s+/);el.innerHTML=ws.map(w=>'<span class="w">'+w+'</span>').join(' ');
 el.querySelectorAll('.w').forEach(s=>{s.style.animationDelay=(t0+i*cfg.step)+'s';i++;});});
document.getAnimations().forEach(a=>a.pause());}"""


def preparar(html, dur, navy):
    bg = ('radial-gradient(1500px 1100px at 85% 0%,#1B3A5C 0%,#0D2033 55%,#081624 100%)' if navy
          else 'radial-gradient(1400px 1000px at 0% 0%,#FBF8F1,#EFE8DA)')
    html = html.replace("</head>", ANIM + "</head>")
    html = html.replace('<div class="f navy', f'<div style="--d:{dur}s" class="f navy').replace('<div class="f ivory', f'<div style="--d:{dur}s" class="f ivory')
    html = re.sub(r'(<div style="--d:[^"]+" class="f [^"]*">)',
                  r'\1' + f'<div class="bg" style="background:{bg}"><div class="glow"></div></div><div class="prog"></div>', html, count=1)
    return html


def peso(html):
    return len(re.sub(r"<[^>]+>", " ", html).split())


async def render_frames(htmls, durs, pasta):
    from playwright.async_api import async_playwright
    clips = []
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": vd.W, "height": vd.H})
        for i, (h, d) in enumerate(zip(htmls, durs)):
            await pg.set_content(preparar(h, d, 'class="f navy' in h)); await pg.wait_for_timeout(300)
            n_txt = await pg.evaluate("document.querySelectorAll('.txt').length ? document.querySelector('.txt').innerText.split(/\\s+/).length : 0")
            step = min(0.22, max(0.08, (d * 0.55) / max(1, n_txt)))
            await pg.evaluate(JS, {"t0": 0.9, "step": step})
            sub = os.path.join(pasta, f"s{i}"); os.makedirs(sub)
            for f in range(int(round(d * FPS))):
                await pg.evaluate("(t)=>document.getAnimations().forEach(a=>{a.currentTime=t})", f * 1000 / FPS)
                await pg.screenshot(path=os.path.join(sub, f"{f:05d}.jpg"), type="jpeg", quality=88)
            clips.append(sub)
        await b.close()
    return clips


def main(js):
    d = json.load(open(js, encoding="utf-8"))
    pasta = os.path.dirname(os.path.abspath(js)); base = os.path.splitext(os.path.abspath(js))[0]
    vd.garantir_fontes()
    htmls = vd.cenas_html(d)
    tr = 0.4
    narr = os.path.join(pasta, d["narracao"]) if d.get("narracao") else None
    if narr:
        tot = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", narr],
                                   capture_output=True, text=True).stdout) + 1.5
        if d.get("tempos"):
            ts = list(d["tempos"]) + [tot]; durs = [ts[i + 1] - ts[i] + (tr if i < len(htmls) - 1 else 0) for i in range(len(htmls))]
        else:
            w = [peso(h) + 6 for h in htmls]; s = sum(w)
            durs = [tot * x / s + (tr if i < len(htmls) - 1 else 0) for i, x in enumerate(w)]
    else:
        durs = [vd.duracao(h) + 0.6 for h in htmls]
    total = sum(durs) - tr * (len(durs) - 1)
    with tempfile.TemporaryDirectory() as t:
        clips = asyncio.run(render_frames(htmls, durs, t))
        import shutil; shutil.copy(os.path.join(clips[0], "00045.jpg"), base + "_capa.jpg")
        musica = os.path.join(pasta, d["musica"]) if d.get("musica") else os.path.join(t, "trilha.wav")
        if not d.get("musica"):
            est = d.get("estilo_musica", "seriado")
            ger, bpm = trilha.ESTILOS.get(est, (trilha.gerar, 88))
            st = ger(total + 1, bpm, sum(map(ord, d["id"])))
            if est == "nenhuma": st = st * 0  # só a voz, sem fundo musical
            trilha.salvar(st, musica)
        ins, filt = [], []
        for i, c in enumerate(clips):
            ins += ["-framerate", str(FPS), "-i", os.path.join(c, "%05d.jpg")]
            filt.append(f"[{i}:v]format=yuv420p,setsar=1[v{i}]")
        ult, off = "v0", durs[0] - tr
        for i in range(1, len(clips)):
            filt.append(f"[{ult}][v{i}]xfade=transition=slideleft:duration={tr}:offset={off:.3f}[x{i}]")
            ult = f"x{i}"; off += durs[i] - tr
        k = len(clips)
        ins += ["-i", musica]
        if narr:
            ins += ["-i", narr]
            filt.append(f"[{k+1}:a]aformat=sample_rates=44100:channel_layouts=stereo,loudnorm=I=-16:TP=-1.5,asplit=2[voz][sc]")
            filt.append(f"[{k}:a]volume=0.22[mus]")
            filt.append("[mus][sc]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[duck]")
            filt.append(f"[voz][duck]amix=inputs=2:duration=first:normalize=0,atrim=0:{total:.2f},afade=t=out:st={total-1.2:.2f}:d=1.2[a]")
        else:
            filt.append(f"[{k}:a]volume=0.55,atrim=0:{total:.2f},afade=t=out:st={total-1.5:.2f}:d=1.5[a]")
        cmd = ["ffmpeg", "-y", *ins, "-filter_complex", ";".join(filt), "-map", f"[{ult}]", "-map", "[a]",
               "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(FPS),
               "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.2f}", "-movflags", "+faststart", base + ".mp4"]
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode: print(r.stderr[-3000:]); sys.exit(1)
    print(f"{base}.mp4 · {total:.1f}s · {len(htmls)} cenas · narração: {'sim' if narr else 'não'}")


if __name__ == "__main__":
    main(sys.argv[1])
