#!/usr/bin/env python3
"""Lot Instagram EDLYA du 28/12/2026 au 3/01/2027 : 7 posts (1080x1350) et 7 stories (1080x1920).
Même DA que les lots précédents : fond #F1EAFC, violet #6B3FA0, encre #22163C, Poppins, Barnaby en bas à droite.
Usage : python3 build.py  -> images dans out/, rapport de contrôle de mise en page (chevauchements, « ? » seul)."""
import html, json, os, re, sys
from playwright.sync_api import sync_playwright

ICI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ICI, "out")
os.makedirs(OUT, exist_ok=True)
NB = "\u00a0"


def fr(s):
    """Typo française : espace insécable avant ? ! : ; et à l'intérieur des guillemets."""
    s = html.escape(s, quote=False)
    s = re.sub(r" ([?!:;»])", NB + r"\1", s)
    s = s.replace("« ", "«" + NB)
    s = re.sub(r"(\d) (?=\S)", "\\1" + NB, s)   # « 3 ans », « 2 mois » jamais coupés
    return s


CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{width:%(W)dpx;height:%(H)dpx;background:#F1EAFC;font-family:Poppins,sans-serif;color:#22163C;position:relative;overflow:hidden}
.coin{position:absolute;z-index:0}
.z{position:relative;z-index:1}
.kicker{font-weight:500;color:#6B3FA0}
h1{font-weight:700;letter-spacing:-.02em}
h1 .v{color:#6B3FA0}
.card{background:#fff;box-shadow:0 22px 50px rgba(107,63,160,.10)}
.cta{position:absolute;display:inline-flex;align-items:center;background:#6B3FA0;color:#fff;font-weight:700;white-space:nowrap;z-index:1}
.site{position:absolute;font-weight:700;color:#6B3FA0;z-index:1}
"""

POST_CSS = """
.wrap{position:absolute;left:70px;top:80px;width:940px}
.kicker{font-size:27px;line-height:36px}
h1{font-size:80px;line-height:86px;margin-top:6px}
.sub{font-size:31px;line-height:42px;margin-top:38px}
.card{border-radius:28px;width:650px;margin-top:34px;overflow:hidden}
.row{display:flex;gap:26px;padding:24px 40px;border-top:2px solid #EEEBF2}
.row:first-child{border-top:0}
.compact .row{padding:17px 40px}
.num{flex:0 0 52px;height:52px;border-radius:10px;background:#6B3FA0;color:#fff;font-weight:700;font-size:26px;display:flex;align-items:center;justify-content:center;margin-top:4px}
.t{font-weight:700;font-size:34px;line-height:42px}
.d{font-size:27px;line-height:36px;color:#595468;margin-top:2px}
.src{font-size:24px;line-height:34px;color:#595468;margin-top:30px;max-width:740px}
.cta{left:70px;top:1160px;height:86px;padding:0 36px;border-radius:43px;font-size:28px}
.site{left:70px;top:1268px;font-size:26px}
.quiz{width:940px}
.qrow{display:flex;align-items:center;gap:30px;padding:30px 40px;border-top:2px solid #EEEBF2}
.qrow:first-child{border-top:0}
.qt{flex:1;font-weight:700;font-size:33px;line-height:40px}
.badge{flex:0 0 120px;height:66px;border-radius:12px;color:#fff;font-weight:700;font-size:30px;display:flex;align-items:center;justify-content:center}
.VRAI{background:#328C59}.FAUX{background:#BF392D}
.site.centre{left:0;width:1080px;text-align:center}
"""

STORY_CSS = """
.wrap{position:absolute;left:80px;top:300px;width:920px}
.kicker{font-size:30px;line-height:40px}
h1{font-size:86px;line-height:97px;margin-top:8px}
.card{position:absolute;left:80px;top:820px;width:920px;border-radius:32px;padding:44px 50px 50px}
.q{font-size:34px;line-height:50px}
.chips{display:flex;flex-wrap:wrap;gap:16px;margin-top:30px}
.chip{background:#F1EAFC;border-radius:18px;padding:14px 30px;font-weight:700;font-size:34px;line-height:52px;color:#6B3FA0}
.cta{left:80px;top:1420px;height:112px;padding:0 44px;border-radius:56px;font-size:36px}
.site{left:80px;top:1576px;font-size:30px}
"""


def page_post(p):
    coin = '<img class="coin" src="coin-post.png" style="left:600px;top:860px">' if p.get("barnaby", True) else ""
    h1 = f'<h1>{fr(p["titre"][0])}<br><span class="v">{fr(p["titre"][1])}</span></h1>'
    sub = f'<p class="sub">{fr(p["sous_titre"])}</p>' if p.get("sous_titre") else ""
    if p["gabarit"] == "liste":
        rows = "".join(f'<div class="row"><div class="num">{i}</div><div><div class="t">{fr(t)}</div><div class="d">{fr(d)}</div></div></div>'
                       for i, (t, d) in enumerate(p["points"], 1))
        card = f'<div class="card{" compact" if len(p["points"]) >= 5 else ""}">{rows}</div>'
    else:
        rows = "".join(f'<div class="qrow"><div class="qt">{fr(t)}</div><div class="badge {r}">{r}</div></div>' for t, r in p["quiz"])
        card = f'<div class="card quiz" style="margin-top:62px">{rows}</div>'
    src = f'<p class="src">{fr(p["source"])}</p>' if p.get("source") else ""
    site_cls = "site" if p.get("barnaby", True) else "site centre"
    return (f'<style>{CSS % {"W": 1080, "H": 1350}}{POST_CSS}</style>{coin}'
            f'<div class="wrap z"><div class="kicker">{fr(p["kicker"])}</div>{h1}{sub}{card}{src}</div>'
            f'<div class="cta">{fr(p["cta"])}</div><div class="{site_cls}">edlya.fr</div>')


def page_story(s):
    l1, l2, l3 = s["titre"]
    h1 = f'<h1>{fr(l1)}<br><span class="v">{fr(l2)}</span><br>{fr(l3)}</h1>'
    chips = "".join(f'<span class="chip">{fr(c)}</span>' for c in s["choix"])
    return (f'<style>{CSS % {"W": 1080, "H": 1920}}{STORY_CSS}</style>'
            f'<img class="coin" src="coin-story.png" style="left:500px;top:1240px">'
            f'<div class="wrap z"><div class="kicker">{fr(s["kicker"])}</div>{h1}</div>'
            f'<div class="card z"><p class="q">{fr(s["question"])}</p><div class="chips">{chips}</div></div>'
            f'<div class="cta">Réponds en message</div><div class="site">edlya.fr</div>')


# Contrôles : texte qui touche Barnaby (zones approximatives de sa tête et de son corps), blocs qui se chevauchent,
# « ? » ou « : » seul en début de ligne, débordement de l'image.
CHECK_JS = r"""
(zones) => {
  const pb = [];
  const W = document.body.clientWidth, H = document.body.clientHeight;
  const boites = [...document.querySelectorAll('.kicker,h1,.sub,.card,.src,.cta,.site')].map(e => [e.className || e.tagName, e.getBoundingClientRect()]);
  for (const [n, r] of boites) {
    if (r.right > W + 1 || r.bottom > H + 1) pb.push(`${n} déborde de l'image`);
    for (const z of zones) if (r.right > z[0] && r.bottom > z[1] && r.left < z[2] && r.top < z[3]) pb.push(`${n} touche Barnaby`);
  }
  for (let i = 0; i < boites.length; i++) for (let j = i + 1; j < boites.length; j++) {
    const a = boites[i][1], b = boites[j][1];
    if (a.left < b.right && b.left < a.right && a.top < b.bottom && b.top < a.bottom &&
        !(boites[i][0].includes('wrap')) && !(a.top <= b.top && a.bottom >= b.bottom && a.left <= b.left && a.right >= b.right) &&
        !(b.top <= a.top && b.bottom >= a.bottom && b.left <= a.left && b.right >= a.right))
      pb.push(`${boites[i][0]} chevauche ${boites[j][0]}`);
  }
  // un signe de ponctuation seul sur sa ligne : on regarde la position de chaque caractère
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let node;
  while ((node = walker.nextNode())) {
    const t = node.textContent;
    for (let k = 0; k < t.length; k++) if ('?:!'.includes(t[k])) {
      const rg = document.createRange(); rg.setStart(node, k); rg.setEnd(node, k + 1);
      const r = rg.getBoundingClientRect();
      const prev = document.createRange(); let m = k - 1; while (m >= 0 && /\s/.test(t[m])) m--;
      if (m >= 0) { prev.setStart(node, m); prev.setEnd(node, m + 1); if (prev.getBoundingClientRect().top + 5 < r.top) pb.push(`« ${t[k]} » seul en début de ligne : ${t.slice(0, 40)}`); }
    }
  }
  const bas = Math.max(...boites.filter(b => !/cta|site/.test(b[0])).map(b => b[1].bottom));
  const cta = document.querySelector('.cta').getBoundingClientRect();
  if (bas > cta.top - 16) pb.push(`le contenu descend trop bas (${Math.round(bas)} px, bouton à ${Math.round(cta.top)} px)`);
  return pb;
}
"""
ZONES_POST = [[835, 905, 1080, 1350], [700, 1180, 1080, 1350]]   # tête et corps, queue
ZONES_STORY = [[700, 1275, 1080, 1920], [530, 1760, 1080, 1920]]


def main():
    lot = json.load(open(os.path.join(ICI, "lot.json"), encoding="utf-8"))
    rapport, ok = [], True
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for e in lot:
            post, story = e["post"], e["story"]
            for nom, contenu, (w, h), zones in (
                    (f'{e["date"]}-post-1.jpg', page_post(post), (1080, 1350), ZONES_POST if post.get("barnaby", True) else []),
                    (f'{e["date"]}-story.jpg', page_story(story), (1080, 1920), ZONES_STORY)):
                pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
                f = os.path.join(ICI, "_page.html")
                open(f, "w", encoding="utf-8").write("<!doctype html><meta charset=utf-8>" + contenu)
                pg.goto("file://" + f)
                pg.evaluate("document.fonts.ready")
                pg.wait_for_timeout(150)
                pbs = pg.evaluate(CHECK_JS, zones)
                pg.screenshot(path=os.path.join(OUT, nom), type="jpeg", quality=92)
                pg.close()
                rapport.append(f'{nom} : {"OK" if not pbs else " ; ".join(pbs)}')
                ok &= not pbs
        b.close()
    print("\n".join(rapport))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
