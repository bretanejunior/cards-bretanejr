# -*- coding: utf-8 -*-
"""Gera a "dica rápida" animada (vídeo vertical 1080x1920, MP4 H.264) na identidade do escritório.

Uso:  python3 video_dica.py ../videos/dicas/V01.json
Saída: ../videos/dicas/V01.mp4 (e a capa V01_capa.jpg)

JSON de entrada:
{
  "id": "V01",
  "area": "Golpes e Fraudes",
  "gancho": "Recebeu ligação do 'banco' pedindo código?",
  "subgancho": "Desligue. Veja o porquê.",            (opcional)
  "cenas": [ {"titulo": "...", "texto": "..."} , ... ],  (2 a 4 cenas)
  "base_legal": "CDC, art. 14 · Súmula 479 do STJ",    (opcional)
  "cta": "Siga para mais dicas como esta."             (opcional)
}
Regras (Provimento 205/2021 OAB): só conteúdo educativo, sem promessa de resultado,
sem casos de clientes, sem valores.
"""
import asyncio, json, os, subprocess, sys, tempfile, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from marca import simbolo

W, H = 1080, 1920
FONTES = {
    "PlayfairDisplay[wght].ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/playfairdisplay/PlayfairDisplay%5Bwght%5D.ttf",
    "Montserrat[wght].ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/montserrat/Montserrat%5Bwght%5D.ttf",
    "Cinzel[wght].ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/cinzel/Cinzel%5Bwght%5D.ttf",
}


def garantir_fontes():
    pasta = os.path.expanduser("~/.fonts"); os.makedirs(pasta, exist_ok=True)
    novas = False
    for nome, url in FONTES.items():
        p = os.path.join(pasta, nome)
        if not os.path.exists(p):
            urllib.request.urlretrieve(url, p); novas = True
    if novas:
        subprocess.run(["fc-cache", "-f"], capture_output=True)


CSS = """<style>*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;font-family:Montserrat;-webkit-font-smoothing:antialiased}
.f{position:relative;width:100%;height:100%;padding:150px 96px 170px;display:flex;flex-direction:column}
.navy{background:radial-gradient(1500px 1100px at 85% 0%,#1B3A5C 0%,#0D2033 55%,#081624 100%);color:#F5F0E6}
.ivory{background:radial-gradient(1400px 1000px at 0% 0%,#FBF8F1,#EFE8DA);color:#0D2033}
.top{display:flex;align-items:center;justify-content:space-between}
.marca{display:flex;align-items:center;gap:22px}
.bn{font-family:Cinzel;font-weight:600;letter-spacing:.1em;font-size:30px;white-space:nowrap;line-height:1}
.bs{font-weight:500;letter-spacing:.22em;font-size:13px;white-space:nowrap;color:#C9A46A;margin-top:10px}
.tag{border:2px solid #C9A46A;color:#C9A46A;border-radius:40px;padding:12px 24px;font-size:17px;white-space:nowrap;font-weight:600;letter-spacing:.14em;text-transform:uppercase}
.mid{flex:1;display:flex;flex-direction:column;justify-content:center}
h1{font-family:'Playfair Display';font-weight:700;font-size:104px;line-height:1.08}
.sub{font-size:44px;line-height:1.4;margin-top:50px;opacity:.9}
.gl{width:150px;height:4px;background:#C9A46A;margin-top:60px}
.num{font-family:'Playfair Display';font-size:190px;color:#B8925A;line-height:.9;font-weight:500}
h2{font-family:'Playfair Display';font-weight:700;font-size:84px;line-height:1.12;margin-top:30px}
.txt{font-size:50px;line-height:1.45;margin-top:50px}
.base{display:flex;gap:18px;align-items:center;font-size:22px;opacity:.85;margin-bottom:30px}
.base b{background:#B8925A;color:#fff;padding:6px 12px;font-size:17px;letter-spacing:.12em}
.rod{display:flex;justify-content:space-between;font-size:24px;opacity:.7;border-top:1px solid rgba(184,146,90,.5);padding-top:26px}
.cta h1{font-size:92px}
.cta em{color:#D9BF8F}
.disc{font-size:22px;opacity:.6;line-height:1.5}
</style>"""


def topo(area, navy, uid):
    fg = "#F5F0E6" if navy else "#0D2033"
    return (f'<div class="top"><div class="marca">{simbolo(84, cut="#0D2033" if navy else "#F5F0E6", uid=uid)}'
            f'<div><div class="bn" style="color:{fg}">BRETANE JÚNIOR</div><div class="bs">SOCIEDADE INDIVIDUAL DE ADVOCACIA</div></div></div>'
            f'<div class="tag">{area}</div></div>')


def pagina(corpo):
    return f"<!doctype html><html><head><meta charset='utf-8'>{CSS}</head><body>{corpo}</body></html>"


def cenas_html(d):
    area = d.get("area", "Dica rápida")
    n = len(d["cenas"]) + 2
    out = [pagina(f'<div class="f navy">{topo(area, True, "a")}<div class="mid"><h1>{d["gancho"]}</h1>'
                  + (f'<div class="sub">{d["subgancho"]}</div>' if d.get("subgancho") else "")
                  + f'<div class="gl"></div></div><div class="rod"><span>@bretanejr · OAB/SE 10.203</span><span>DICA RÁPIDA</span></div></div>')]
    for i, c in enumerate(d["cenas"], 1):
        base = f'<div class="base"><b>BASE LEGAL</b>{d["base_legal"]}</div>' if d.get("base_legal") else ""
        out.append(pagina(f'<div class="f ivory">{topo(area, False, "b%d" % i)}<div class="mid"><div class="num">{i:02d}</div>'
                          f'<h2>{c["titulo"]}</h2><div class="txt">{c["texto"]}</div></div>{base}'
                          f'<div class="rod"><span>@bretanejr</span><span>{i + 1}/{n}</span></div></div>'))
    cta = d.get("cta", "Siga <em>@bretanejr</em> para mais dicas como esta.")
    out.append(pagina(f'<div class="f navy cta">{topo(area, True, "z")}<div class="mid"><h1>{cta}</h1><div class="gl"></div>'
                      f'<div class="sub">Salve e mande para quem precisa saber.</div></div>'
                      f'<div class="disc">Conteúdo de caráter informativo. Cada situação exige análise individual por profissional habilitado.<br>'
                      f'Bretane Júnior · OAB/SE 10.203 · bretanejunior.adv.br</div></div>'))
    return out


def duracao(html_texto):
    import re
    palavras = len(re.sub(r"<[^>]+>", " ", html_texto).split())
    return max(3.2, min(7.0, 1.6 + palavras * 0.33))


async def render(htmls, pasta):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": W, "height": H})
        arqs = []
        for i, h in enumerate(htmls):
            await pg.set_content(h); await pg.wait_for_timeout(250)
            f = os.path.join(pasta, f"c{i}.png"); await pg.screenshot(path=f); arqs.append(f)
        await b.close()
    return arqs


def montar(pngs, durs, saida):
    fps, tr = 30, 0.5
    ins, filt = [], []
    for i, (p, d) in enumerate(zip(pngs, durs)):
        ins += ["-loop", "1", "-t", f"{d:.2f}", "-i", p]
        fr = int(d * fps)
        filt.append(f"[{i}:v]scale=1188:2112,zoompan=z='min(1+0.0009*on,1.1)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
                    f":d={fr}:s={W}x{H}:fps={fps},format=yuv420p,setsar=1[v{i}]")
    ult, off = "v0", durs[0] - tr
    for i in range(1, len(pngs)):
        filt.append(f"[{ult}][v{i}]xfade=transition=fade:duration={tr}:offset={off:.2f}[x{i}]")
        ult = f"x{i}"; off += durs[i] - tr
    total = sum(durs) - tr * (len(durs) - 1)
    cmd = ["ffmpeg", "-y", *ins, "-f", "lavfi", "-t", f"{total:.2f}", "-i", "anullsrc=r=44100:cl=stereo",
           "-filter_complex", ";".join(filt), "-map", f"[{ult}]", "-map", f"{len(pngs)}:a",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(fps),
           "-c:a", "aac", "-shortest", "-movflags", "+faststart", saida]
    subprocess.run(cmd, check=True, capture_output=True)
    return total


def main(js):
    d = json.load(open(js, encoding="utf-8"))
    assert 2 <= len(d["cenas"]) <= 4, "use de 2 a 4 cenas"
    garantir_fontes()
    htmls = cenas_html(d)
    durs = [duracao(h) for h in htmls]
    with tempfile.TemporaryDirectory() as t:
        pngs = asyncio.run(render(htmls, t))
        base = os.path.splitext(js)[0]
        from PIL import Image
        Image.open(pngs[0]).convert("RGB").save(base + "_capa.jpg", quality=92)
        total = montar(pngs, durs, base + ".mp4")
    print(f"{base}.mp4 · {total:.1f}s · {len(htmls)} cenas")


if __name__ == "__main__":
    main(sys.argv[1])
