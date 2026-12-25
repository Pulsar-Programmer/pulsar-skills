#!/usr/bin/env python3
"""Build the pulsar-show page: show.py changes.json out.html"""
import base64
import html
import json
import struct
import sys
from pathlib import Path

STYLE = """
:where(:root) { color-scheme: light dark }
body { --line: var(--border, light-dark(#e4e4e7, #2e2e32)); --panel: var(--card, light-dark(#fafafa, #18181b));
  --stage: var(--muted, light-dark(#f1f1f4, #212125)); --text: var(--foreground, light-dark(#18181b, #fafafa));
  --quiet: var(--muted-foreground, light-dark(#71717a, #a1a1aa)); --hot: var(--primary, light-dark(#c2552f, #e07a55));
  max-width: 760px; margin: auto; color: var(--text); font: 14px/1.5 var(--font-sans, system-ui, sans-serif) }
section { margin-bottom: 36px }
header { display: flex; gap: 16px; align-items: center; justify-content: space-between; margin-bottom: 12px }
h2 { margin: 0; font-size: 17px; font-weight: 600; line-height: 1.35; letter-spacing: -.01em; text-wrap: balance }
a { flex: none; padding: 5px 13px; border: 1px solid var(--line); border-radius: 99px; color: inherit; font-size: 13px; font-weight: 500; text-decoration: none }
a:hover { background: var(--stage) }
.card { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 260px), 1fr)); gap: 1px; overflow: hidden;
  background: var(--line); border: 1px solid var(--line); border-radius: 14px }
figure { display: flex; flex-direction: column; min-width: 0; margin: 0; background: var(--panel) }
figcaption, .ends { padding: 9px 14px; color: var(--quiet); font-size: 12px; font-weight: 500 }
.after { color: var(--text) }
.after::before { content: ""; display: inline-block; width: 7px; height: 7px; margin-right: 7px; border-radius: 9px; background: var(--hot) }
.stage { display: grid; flex: 1; place-items: center; padding: 24px 18px; background: var(--stage) }
.shot { position: relative; display: block; border-radius: 9px; box-shadow: 0 0 0 1px #8883, 0 10px 28px -10px #0007 }
.shot img { display: block; max-width: 100%; max-height: 460px; border-radius: 9px }
.mark { position: absolute; border-radius: 9px; box-shadow: 0 0 0 2px var(--hot), 0 0 0 6px color-mix(in srgb, var(--hot) 25%, transparent); pointer-events: none }
pre { box-sizing: border-box; width: 100%; margin: 0; padding: 14px 0; overflow-x: auto; font: 13px/1.7 var(--font-mono, ui-monospace, monospace) }
pre span { display: block; padding: 0 16px; border-left: 2px solid transparent; white-space: pre }
pre .new { border-color: var(--hot); background: color-mix(in srgb, var(--hot) 14%, transparent) }
.ends { display: flex; justify-content: space-between }
.clip { overflow: hidden; border-radius: 9px }
.slide .old { position: absolute; inset: 0; clip-path: inset(0 calc(100% - var(--x)) 0 0) }
.slide i { position: absolute; inset: 0 auto 0 var(--x); width: 2px; margin-left: -1px; background: var(--hot); pointer-events: none }
.slide i::after { content: "\\2194"; position: absolute; bottom: 14px; left: 50%; width: 30px; translate: -50%; border-radius: 99px;
  background: var(--hot); color: var(--primary-foreground, #fff); font: 600 16px/30px system-ui; text-align: center; box-shadow: 0 2px 8px #0006 }
.slide input { position: absolute; inset: 0; width: 100%; height: 100%; margin: 0; opacity: 0; cursor: ew-resize }
.slide:focus-within { outline: 2px solid var(--hot); outline-offset: 3px }
footer { color: var(--quiet); font-size: 13px }
footer b { color: var(--text); font-weight: 500 }
"""


def is_image(value):
    return value.endswith(".png") and "\n" not in value


def load(path):
    data = Path(path).read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        sys.exit(f"Not a PNG: {path}")
    return data, struct.unpack(">II", data[16:24])


def image(path, alt, extra=""):
    source = base64.b64encode(load(path)[0]).decode()
    return f'<img{extra} alt="{html.escape(alt)}" src="data:image/png;base64,{source}">'


def ring(mark, size):
    if not mark:
        return ""
    x, y, w, h = mark
    if min(x, y) < 0 or x + w > size[0] or y + h > size[1]:
        sys.exit(f"mark {mark} is outside the {size[0]}x{size[1]} image")
    left, top, width, height = (100 * v / size[i % 2] for i, v in enumerate(mark))
    return f'<span class="mark" style="left:{left:.2f}%;top:{top:.2f}%;width:{width:.2f}%;height:{height:.2f}%"></span>'


def stage(value, other, alt, mark=None):
    if is_image(value):
        return f'<div class="stage"><div class="shot">{image(value, alt)}{ring(mark, load(value)[1])}</div></div>'
    old = other.splitlines() if other else value.splitlines()
    lines = (f'<span{"" if line in old else " class=new"}>{html.escape(line) or " "}</span>' for line in value.splitlines())
    return f"<pre>{''.join(lines)}</pre>"


def card(change):
    text, after, before, mark = change["text"], change["after"], change.get("before"), change.get("mark")
    if not before:
        return f'<div class="card"><figure>{stage(after, None, text, mark)}</figure></div>'
    if is_image(before) and is_image(after):
        size = load(after)[1]
        # Two wide screens side by side are too small to read, so they share one frame.
        if size == load(before)[1] and size[0] >= 1000 and size[0] > size[1]:
            # Before covers the left side, so start where it leaves the marked change visible.
            start = min(50, max(0, 100 * mark[0] / size[0] - 2)) if mark else 50
            return (
                f'<div class="card"><figure><div class="stage"><div class="shot slide" style="--x:{start:.1f}%"><div class="clip">'
                + image(after, f"After: {text}") + ring(mark, size)
                + image(before, "Before", ' class="old"')
                + f'</div><i></i><input type="range" value="{start:.1f}" step="any" aria-label="Compare before and after"'
                + ' oninput="this.parentNode.style.setProperty(\'--x\', this.value + \'%\')"></div></div>'
                + '<div class="ends"><span>Before</span><span class="after">After</span></div></figure></div>'
            )
    return (
        f'<div class="card"><figure><figcaption>Before</figcaption>{stage(before, None, "Before")}</figure>'
        f'<figure><figcaption class="after">After</figcaption>{stage(after, before, f"After: {text}", mark)}</figure></div>'
    )


def section(change):
    link = change.get("link", "")
    if link and not link.startswith(("http://", "https://")):
        sys.exit(f"Not a web link: {link}")
    button = f'<a href="{html.escape(link)}" target="_blank" rel="noreferrer">Try it</a>' if link else ""
    return f'<section><header><h2>{html.escape(change["text"])}</h2>{button}</header>{card(change)}</section>'


def main(source, target):
    page = json.loads(Path(source).read_text())
    unseen = page.get("unseen")
    Path(target).write_text(
        '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
        f"<title>What changed</title><style>{STYLE}</style></head><body>"
        + "".join(map(section, page["changes"]))
        + (f"<footer><b>Not seen</b> &nbsp;{html.escape(unseen)}</footer>" if unseen else "")
        + "</body></html>"
    )


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
