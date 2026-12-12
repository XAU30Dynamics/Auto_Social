#!/usr/bin/env python3
"""Social post visuals: one 1080x1350 picture per post, safe on Instagram and TikTok.

  python3 visuals/tools/make_posts.py visuals/strategydynamics/posts.json            # every post
  python3 visuals/tools/make_posts.py visuals/strategydynamics/posts.json 03 07      # only these ids
  python3 visuals/tools/make_posts.py visuals/strategydynamics/posts.json --safe     # also draw the TikTok overlay check

The spec file names the brand (colours, mark, wordmark, url), the source folder and the posts. Each post is a headline,
a few real screenshots cropped and placed, optional callouts, and a call to action. Output: <out>/<id>-<slug>.jpg (what
gets posted; TikTok refuses PNG), .png, manifest.json (what each picture shows, for the caption writer) and sheet.jpg.

SAFE ZONE (the reason for this tool). 4:5 is the tallest picture Instagram shows whole. TikTok shows a 4:5 photo centred
on a 9:16 screen and lays its own buttons down the right side and its caption over the bottom. So on this canvas:
  no words or call to action below y = 1215, and none right of x = 930 below y = 560.
Screenshots may run under both. `--safe` draws those two areas in red so a layout can be checked by eye.

LAYOUTS (Dec 2026). Every post still has the brand mark, blooms and fine print; what goes between is up to the post:
  classic     kicker + headline at the top, one or more `visuals`, CTA. The default; nothing to set.
  panels      `panels`: several crops joined into one framed panel (curve over its numbers) or side by side
              (before vs after). Each part can carry a coloured label chip.
  big number  `numbers` with an optional `label` under each: one huge figure carries the post.
  full bleed  a visual with x 0, y 0, w 1080, h 1350, r 0, flat, plus a tall bottomScrim; headline low via textY.
  statement   no visuals, big headSize, optional `ghost` (a huge faint numeral or word behind the text).
  cover       `counter` ("1/7", top right) and `swipe` ("Swipe" + arrow, in place of the CTA) for carousel slides.
  carousel    `slides`: a list of extra slides (each like a post: headline, sub, shows, visuals...) after this cover.
              Written as <id>-<slug>-s2.jpg ... and listed under the cover's manifest entry; the rotation posts the
              cover and its slides as one carousel on Instagram and TikTok (Threads gets the cover).
`align: "center"` centres kicker, headline and sub. `cta: ""` drops the CTA button. A spec may say
`brandFrom: "<other spec.json>"` to borrow that spec's brand block.
"""
import html
import json
import os
import subprocess
import sys
import tempfile
import urllib.parse

from PIL import Image

W, H = 1080, 1350
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
SAFE_BOTTOM, SAFE_RIGHT, SAFE_RIGHT_FROM = 1215, 930, 560


def url(p):
    return "file://" + urllib.parse.quote(os.path.abspath(p))


def css(brand, src_dir=""):
    """Optional brand keys, all defaulting to the first (StrategyDynamics) look: fonts = [{family, file, weight}] loaded
    from the sources folder, headFont / headWeight / headTracking / headCase / headLine, markFont / markWeight /
    markTracking, kickerFont, bodyFont, subColor, ctaInk."""
    serif = '"New York",ui-serif,Georgia,serif'
    hf, mf = brand.get("headFont", serif), brand.get("markFont", brand.get("headFont", serif))
    faces = "".join(f'@font-face{{font-family:"{f["family"]}";src:url("{url(os.path.join(src_dir, f["file"]))}");font-weight:{f.get("weight", "100 900")}}}' for f in brand.get("fonts", []))
    return faces + f"""
:root{{color-scheme:dark}}
*{{box-sizing:border-box}}
html,body{{margin:0;width:{W}px;height:{H}px;overflow:hidden;background:{brand['field']}}}
body{{position:relative;font-family:{brand.get("bodyFont", '-apple-system,"SF Pro Display",system-ui,sans-serif')};color:#F4F5F7;-webkit-font-smoothing:antialiased}}
.bloom{{position:absolute;border-radius:50%;filter:blur(120px)}}
.stars{{position:absolute;inset:0;opacity:.5}}
.brand{{position:absolute;left:64px;top:54px;display:flex;align-items:center;gap:14px;font-family:{mf};font-size:34px;font-weight:{brand.get("markWeight", 600)};letter-spacing:{brand.get("markTracking", "-.01em")}}}
.brand img{{height:46px}}
.brand b{{font-weight:inherit;color:{brand['accentText']}}}
.k{{position:absolute;left:64px;font-size:21px;letter-spacing:.22em;text-transform:uppercase;font-weight:700;font-family:{brand.get("kickerFont", "inherit")}}}
h1{{position:absolute;left:64px;margin:0;font-family:{hf};font-weight:{brand.get("headWeight", 500)};letter-spacing:{brand.get("headTracking", "-.012em")};line-height:{brand.get("headLine", 1.04)};text-transform:{brand.get("headCase", "none")}}}
h1 em{{font-style:normal}}
.s{{position:absolute;left:64px;font-size:30px;line-height:1.32;color:{brand.get("subColor", "#C3C8D2")}}}
.v{{position:absolute;overflow:hidden;box-shadow:0 0 0 1.5px rgba(255,255,255,.13),0 40px 110px rgba(0,0,0,.7)}}
.v img{{display:block;position:absolute;left:0;top:0;max-width:none}}
.scrim{{position:absolute;left:0;right:0;pointer-events:none}}
.cta{{position:absolute;left:64px;display:flex;align-items:center;gap:20px}}
.cta .p{{height:68px;padding:0 34px;border-radius:999px;display:flex;align-items:center;font-size:28px;font-weight:700;color:{brand.get("ctaInk", "#04140C")};box-shadow:0 0 44px var(--glow)}}
.cta .u{{font-size:26px;font-weight:600;color:#F4F5F7;text-shadow:0 2px 14px rgba(0,0,0,.9)}}
.fine{{position:absolute;left:64px;right:64px;top:1262px;font-size:15px;line-height:1.35;color:#7F8594;text-shadow:0 1px 8px rgba(0,0,0,.9)}}
.call{{position:absolute;padding:11px 18px;border-radius:16px;font-size:23px;font-weight:650;line-height:1.2;color:#F4F5F7;background:rgba(10,12,18,.86);border:1.5px solid var(--ink);box-shadow:0 10px 40px rgba(0,0,0,.6);-webkit-backdrop-filter:blur(10px)}}
.call small{{display:block;font-size:17px;font-weight:500;color:#AEB4C0;margin-top:3px}}
.num{{position:absolute;font-family:{hf};font-weight:{brand.get("headWeight", 500)};line-height:1;letter-spacing:-.02em}}
.pills{{position:absolute;display:flex;flex-wrap:wrap;gap:10px}}
.pills span{{padding:10px 19px;border-radius:999px;font-size:24px;font-weight:600;border:1.5px solid;background:rgba(255,255,255,.04)}}
.pills .g{{flex-basis:100%;border:0;background:none;padding:9px 0 0;font-size:17px;letter-spacing:.2em;text-transform:uppercase;color:#8A90A0}}
svg.o{{position:absolute;left:0;top:0;overflow:visible}}
"""


def stars(seed):
    out, x = [], seed * 7919 + 13
    for _ in range(70):
        x = (x * 1103515245 + 12345) % 2147483648
        px = x % W
        x = (x * 1103515245 + 12345) % 2147483648
        py = x % H
        x = (x * 1103515245 + 12345) % 2147483648
        r, a = 1 + (x % 3) * .5, .15 + (x % 50) / 100
        out.append(f'<circle cx="{px}" cy="{py}" r="{r}" fill="rgba(255,255,255,{a:.2f})"/>')
    return f'<svg class="stars" width="{W}" height="{H}">{"".join(out)}</svg>'


def visual(v, src_dir):
    """A cropped screenshot placed on the canvas. crop = [x0, y0, x1, y1] as fractions of the source."""
    path = os.path.join(src_dir, v["src"])
    iw, ih = Image.open(path).size
    x0, y0, x1, y1 = v.get("crop", [0, 0, 1, 1])
    w = v["w"]
    scale = w / ((x1 - x0) * iw)
    h = v.get("h") or (y1 - y0) * ih * scale
    t = []
    if v.get("ry") or v.get("rx") or v.get("rz"):
        t.append(f'perspective({v.get("persp", 2200)}px) rotateY({v.get("ry", 0)}deg) rotateX({v.get("rx", 0)}deg) rotate({v.get("rz", 0)}deg)')
    style = (f'left:{v["x"]}px;top:{v["y"]}px;width:{w}px;height:{h:.1f}px;border-radius:{v.get("r", 30)}px;'
             f'{"transform:" + " ".join(t) + ";" if t else ""}{"transform-origin:" + v["origin"] + ";" if v.get("origin") else ""}'
             f'{"box-shadow:none;" if v.get("flat") else ""}{"opacity:" + str(v["opacity"]) + ";" if v.get("opacity") else ""}')
    return (f'<div class="v" style="{style}"><img src="{url(path)}" style="width:{iw * scale:.1f}px;'
            f'left:{-x0 * iw * scale:.1f}px;top:{-y0 * ih * scale:.1f}px"></div>')


def fill(path, crop, pw, ph):
    """An <img> that covers a pw x ph box with the crop, centred (like object-fit: cover)."""
    iw, ih = Image.open(path).size
    x0, y0, x1, y1 = crop
    cw, ch = (x1 - x0) * iw, (y1 - y0) * ih
    s = max(pw / cw, ph / ch)
    left, top = -x0 * iw * s - (cw * s - pw) / 2, -y0 * ih * s - (ch * s - ph) / 2
    return f'<img src="{url(path)}" style="position:absolute;max-width:none;width:{iw * s:.1f}px;left:{left:.1f}px;top:{top:.1f}px">'


def panel(pn, src_dir, ink):
    """Crops joined into one panel. dir col = stacked (one frame, hairline dividers), row = side by side.
    gap > 0 gives each part its own frame. Each part: src, crop, optional h (col) and label / labelColor."""
    parts, x, y, w = pn["parts"], pn["x"], pn["y"], pn["w"]
    row, gap, r = pn.get("dir", "col") == "row", pn.get("gap", 0), pn.get("r", 30)
    n = len(parts)
    boxes, cx, cy = [], 0, 0
    for i, pt in enumerate(parts):
        path = os.path.join(src_dir, pt["src"])
        crop = pt.get("crop", [0, 0, 1, 1])
        if row:
            pw = (w - gap * (n - 1)) / n
            ph = pn["h"]
        else:
            pw = w
            iw, ih = Image.open(path).size
            ph = pt.get("h") or (crop[3] - crop[1]) * ih * pw / ((crop[2] - crop[0]) * iw)
        boxes.append((cx, cy, pw, ph, path, crop, pt))
        if row:
            cx += pw + (gap or 0)
        else:
            cy += ph + (gap or 0)
    tw = w
    th = pn["h"] if row else cy - (gap or 0)
    out = []
    frame = "box-shadow:0 0 0 1.5px rgba(255,255,255,.13),0 40px 110px rgba(0,0,0,.7)"
    for i, (bx, by, pw, ph, path, crop, pt) in enumerate(boxes):
        rad = f"border-radius:{r}px;{frame};" if gap else ""
        div = ""
        if not gap and i:
            div = (f'<div style="position:absolute;left:0;top:0;{"width:2px;height:100%" if row else "height:2px;width:100%"};'
                   f'background:rgba(255,255,255,.16);z-index:2"></div>')
        lab = ""
        if pt.get("label"):
            col = pt.get("labelColor", ink)
            lab = (f'<div style="position:absolute;left:18px;top:18px;z-index:3;padding:9px 16px 8px;border-radius:999px;font-size:19px;'
                   f'font-weight:800;letter-spacing:.16em;text-transform:uppercase;color:{col};background:rgba(8,9,12,.86);'
                   f'border:1.5px solid {col}">{html.escape(pt["label"])}</div>')
        out.append(f'<div style="position:absolute;overflow:hidden;left:{bx:.1f}px;top:{by:.1f}px;width:{pw:.1f}px;height:{ph:.1f}px;{rad}">'
                   f'{fill(path, crop, pw, ph)}{div}{lab}</div>')
    outer = "" if gap else f"overflow:hidden;border-radius:{r}px;{frame};"
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{tw:.1f}px;height:{th:.1f}px;{outer}">{"".join(out)}</div>'


def callout(c):
    """A label with a line to a point: at = the point on the canvas, x/y = the label's top left."""
    ax, ay = c["at"]
    lx, ly = c["x"], c["y"]
    sx, sy = c.get("from", [lx + 30, ly + (0 if ay < ly else 50)])
    line = (f'<svg class="o" width="{W}" height="{H}"><path d="M{sx} {sy} L{ax} {ay}" stroke="var(--ink)" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
            f'<circle cx="{ax}" cy="{ay}" r="9" fill="none" stroke="var(--ink)" stroke-width="2.5"/><circle cx="{ax}" cy="{ay}" r="3.5" fill="var(--ink)"/></svg>')
    sub = f'<small>{html.escape(c["sub"])}</small>' if c.get("sub") else ""
    return line + f'<div class="call" style="left:{lx}px;top:{ly}px;{"max-width:" + str(c["mw"]) + "px;" if c.get("mw") else ""}">{html.escape(c["text"])}{sub}</div>'


def page(brand, p, src_dir, n, safe):
    wash = brand["washes"][p.get("wash", brand["defaultWash"])]
    b1, b2, ink, glow = wash["bloom1"], wash["bloom2"], wash["ink"], wash["glow"]
    ty = p.get("textY", 150)
    hs = p.get("headSize", 84)
    lines = p["headline"].split("|")
    head = "<br>".join(f'<em style="color:{ink}">{html.escape(l[1:])}</em>' if l.startswith("*") else html.escape(l) for l in lines)
    hy = ty + 40
    sy = hy + len(lines) * hs * 1.04 + 22
    body = [
        f'<div class="bloom" style="width:900px;height:760px;left:-260px;top:-240px;opacity:.5;background:radial-gradient(circle,{b1},transparent 70%)"></div>',
        f'<div class="bloom" style="width:820px;height:820px;right:-320px;top:520px;opacity:.32;background:radial-gradient(circle,{b2},transparent 70%)"></div>',
        f'<div class="bloom" style="width:1000px;height:700px;left:40px;bottom:-380px;opacity:.28;background:radial-gradient(circle,{b1},transparent 70%)"></div>',
        stars(n) if brand.get("stars", True) else "",
    ]
    for g in p.get("ghost", []):
        body.append(f'<div class="num" style="left:{g["x"]}px;top:{g["y"]}px;font-size:{g.get("size", 620)}px;color:{g.get("color", "rgba(255,255,255,.045)")}">{html.escape(g["text"])}</div>')
    body += [visual(v, src_dir) for v in p.get("visuals", []) if not v.get("front")]
    body += [panel(pn, src_dir, ink) for pn in p.get("panels", [])]
    if p.get("topScrim"):
        body.append(f'<div class="scrim" style="top:0;height:{p["topScrim"]}px;background:linear-gradient(180deg,{brand["field"]} 0%,{brand["field"]}F2 55%,transparent)"></div>')
    bs = p.get("bottomScrim", 360)
    if bs:
        body.append(f'<div class="scrim" style="bottom:0;height:{bs}px;background:linear-gradient(0deg,{brand["field"]} 0%,{brand["field"]}F7 50%,{brand["field"]}99 72%,transparent)"></div>')
    body += [visual(v, src_dir) for v in p.get("visuals", []) if v.get("front")]
    wm = brand["wordmark"]
    body.append(f'<div class="brand"><img src="{url(os.path.join(src_dir, brand["mark"]))}"><span>{wm[0]}<b>{wm[1]}</b></span></div>')
    mid = p.get("align") == "center"
    ctr = "left:0;width:1080px;text-align:center;"
    if p.get("kicker"):
        body.append(f'<div class="k" style="top:{ty}px;color:{ink};{ctr if mid else ""}">{html.escape(p["kicker"])}</div>')
    body.append(f'<h1 style="top:{hy}px;font-size:{hs}px;{ctr if mid else "width:" + str(p.get("headW", 960)) + "px"}">{head}</h1>')
    if p.get("sub"):
        sw = p.get("subW", 860)
        body.append(f'<div class="s" style="top:{sy:.0f}px;width:{sw}px;{"left:" + str((W - sw) // 2) + "px;text-align:center" if mid else ""}">{html.escape(p["sub"])}</div>')
    for nm in p.get("numbers", []):
        body.append(f'<div class="num" style="left:{nm["x"]}px;top:{nm["y"]}px;font-size:{nm.get("size", 150)}px;color:{nm.get("color", ink)}">{html.escape(nm["text"])}</div>')
        if nm.get("label"):
            body.append(f'<div class="k" style="left:{nm["x"] + nm.get("labelX", 8)}px;top:{nm["y"] + nm.get("size", 150) * nm.get("labelGap", 1.1):.0f}px;color:{nm.get("labelColor", "#C3C8D2")}">{html.escape(nm["label"])}</div>')
    for pl in p.get("pills", []):
        spans = "".join(f'<span class="g">{html.escape(t[1:])}</span>' if t.startswith("#") else f'<span style="color:{pl.get("color", ink)};border-color:{pl.get("color", ink)}55">{html.escape(t)}</span>' for t in pl["items"])
        body.append(f'<div class="pills" style="left:{pl["x"]}px;top:{pl["y"]}px;width:{pl["w"]}px">{spans}</div>')
    body += [callout(c) for c in p.get("callouts", [])]
    cy = p.get("ctaY", 1128)
    if p.get("swipe"):
        body.append(f'<div class="cta" style="top:{cy}px"><div class="u" style="font-size:30px;color:{ink}">{html.escape(p["swipe"])} &#8594;</div><div class="u" style="color:#8A90A0">{brand["url"]}</div></div>')
    elif p.get("cta", True) != "":
        body.append(f'<div class="cta" style="top:{cy}px"><div class="p" style="background:linear-gradient(90deg,{brand["cta"][0]},{brand["cta"][1]},{brand["cta"][2]})">{html.escape(p.get("cta", brand["defaultCta"]))}</div><div class="u">{brand["url"]}</div></div>')
    if p.get("counter"):
        body.append(f'<div style="position:absolute;right:64px;top:62px;font-size:24px;font-weight:700;letter-spacing:.12em;color:#AEB4C0">{html.escape(p["counter"])}</div>')
    fine = p.get("fine", brand.get("fine", ""))
    if fine:
        body.append(f'<div class="fine">{html.escape(fine)}</div>')
    if safe:
        body.append(f'<div style="position:absolute;left:0;right:0;top:{SAFE_BOTTOM}px;bottom:0;background:rgba(255,0,0,.28)"></div>'
                    f'<div style="position:absolute;left:{SAFE_RIGHT}px;right:0;top:{SAFE_RIGHT_FROM}px;height:{SAFE_BOTTOM - SAFE_RIGHT_FROM}px;background:rgba(255,0,0,.28)"></div>')
    return f'<!doctype html><meta charset="utf-8"><style>{css(brand, src_dir)}body{{--ink:{ink};--glow:{glow}}}</style><body>{"".join(body)}</body>'


def shoot(doc, out_png):
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f:
        f.write(doc)
    raw = out_png + ".2x.png"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", "--force-device-scale-factor=2",
                    f"--window-size={W},{H}", f"--screenshot={raw}", "file://" + f.name], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    os.unlink(f.name)
    im = Image.open(raw).convert("RGB").crop((0, 0, W * 2, H * 2)).resize((W, H), Image.LANCZOS)
    os.unlink(raw)
    im.save(out_png, optimize=True)
    im.save(out_png[:-4] + ".jpg", quality=93, subsampling=0)
    return im


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    safe = "--safe" in sys.argv
    spec_path = os.path.abspath(args[0])
    only = set(args[1:])
    spec = json.load(open(spec_path))
    base = os.path.dirname(spec_path)
    if spec.get("brandFrom"):
        other = os.path.join(base, spec["brandFrom"])
        spec.setdefault("brand", json.load(open(other))["brand"])
    src_dir, out_dir = os.path.join(base, spec["sources"]), os.path.join(base, spec["out"] + ("-safecheck" if safe else ""))
    os.makedirs(out_dir, exist_ok=True)
    manifest, thumbs = [], []
    for n, p in enumerate(spec["posts"], 1):
        name = f'{p["id"]}-{p["slug"]}'
        out = os.path.join(out_dir, name + ".png")
        if not only or p["id"] in only:
            shoot(page(spec["brand"], p, src_dir, n, safe), out)
            print(name)
        if os.path.exists(out):
            thumbs.append(out)
        entry = {"id": p["id"], "file": name + ".jpg", "png": name + ".png", "feature": p.get("feature"), "pillar": p.get("pillar"),
                 "headline": p["headline"].replace("|", " ").replace("*", ""), "sub": p.get("sub"), "cta": p.get("cta", spec["brand"]["defaultCta"]),
                 "shows": p.get("shows"), "angle": p.get("angle"), "facts": p.get("facts", [])}
        # Carousel: the post itself is slide 1 (the cover); `slides` are slides 2..N, each a post-like dict that borrows the
        # cover's wash and kicker. Files are <id>-<slug>-s2.jpg ... The rotation posts them together (Instagram, TikTok).
        if p.get("slides"):
            total = len(p["slides"]) + 1
            entry["slides"] = []
            for k, sl in enumerate(p["slides"], 2):
                q = {"wash": p.get("wash"), "kicker": p.get("kicker", ""), "fine": p.get("fine"), "counter": f"{k}/{total}", "cta": ""}
                q = {kk: vv for kk, vv in q.items() if vv is not None}
                q.update(sl)
                sname = f"{name}-s{k}"
                if not only or p["id"] in only:
                    shoot(page(spec["brand"], q, src_dir, n, safe), os.path.join(out_dir, sname + ".png"))
                    print(sname)
                entry["slides"].append({"file": sname + ".jpg", "headline": q["headline"].replace("|", " ").replace("*", ""), "sub": q.get("sub"), "shows": q.get("shows")})
        manifest.append(entry)
    if not safe:
        json.dump({"brand": spec["brand"]["name"], "size": [W, H], "posts": manifest}, open(os.path.join(out_dir, "manifest.json"), "w"), indent=1)
    cols, tw = 5, 324
    th = int(tw * H / W)
    sheet = Image.new("RGB", (cols * (tw + 12) + 12, ((len(thumbs) + cols - 1) // cols) * (th + 12) + 12), (14, 15, 20))
    for i, t in enumerate(thumbs):
        sheet.paste(Image.open(t).resize((tw, th), Image.LANCZOS), (12 + (i % cols) * (tw + 12), 12 + (i // cols) * (th + 12)))
    sheet.save(os.path.join(out_dir, "sheet.jpg"), quality=88)


if __name__ == "__main__":
    main()
