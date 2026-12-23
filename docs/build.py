#!/usr/bin/env python3
"""Regenera docs/assets/data.js a partir de los markdown del repo. Solo stdlib.

Uso: python3 docs/build.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
YS = ROOT / "produccion/yellow-string"
HEX = re.compile(r"`(#[0-9A-Fa-f]{6})`")
BANNED = re.compile(r"shinkai|ghibli|miyazaki|ufotable|pixar|disney|tarantino|nolan|your name|in the style of", re.I)


def sections(text, level="## "):
    """{titulo: cuerpo} por cada encabezado del nivel dado."""
    out, cur = {}, None
    for line in text.splitlines():
        if line.startswith(level):
            cur = line[len(level):].strip()
            out[cur] = []
        elif cur is not None:
            out[cur].append(line)
    return {k: "\n".join(v).strip() for k, v in out.items()}


def ref_items(body):
    items = []
    for line in body.splitlines():
        m = re.match(r"^- \*\*(.+?)\*\*:?\s*(.*)$", line)
        sub = re.match(r"^\s+- \*\*(.+?)\*\*\s*(.*)$", line)
        if sub and items:
            items[-1]["notes"].append({"label": sub[1].rstrip(":"), "text": sub[2]})
        elif m:
            items.append({"title": m[1].rstrip(":").rstrip("."), "body": m[2].lstrip(":. "), "notes": []})
    return items


def references():
    secs = sections((ROOT / "REFERENCIAS.md").read_text())
    keep = ["Películas / anime", "Directores y estudios", "Banda sonora", "Kits y recursos"]
    return [{"title": k, "items": ref_items(secs[k])} for k in keep if k in secs]


def tools():
    text = (ROOT / "HERRAMIENTAS.md").read_text()
    intro = [l for l in text.partition("\n## ")[0].splitlines()[1:] if l.strip()]
    secs = sections(text)
    return {"intro": intro, "unchecked": secs.pop("Sin comprobar"),
            "groups": [{"title": k, "items": ref_items(v)} for k, v in secs.items()]}


def flow():
    secs = sections((ROOT / "produccion/FLUJO.md").read_text())
    cost = next(k for k in secs if k.startswith("Cuánto cuesta"))
    rows = [[c.strip() for c in r.split("|")] for r in re.findall(r"^\|(.+)\|$", secs[cost], re.M)]
    lines = lambda k: [l for l in secs[k].splitlines() if l.strip()]
    return {
        "steps": [{"title": k.split(". ", 1)[1], "body": [l for l in v.splitlines() if l.strip()]}
                  for k, v in sections(secs["Pasos"], "### ").items()],
        "cost": {"title": cost, "note": secs[cost].partition("\n")[0], "head": rows[0], "rows": rows[2:]},
        "variants": [l[2:] for l in lines("Variantes por formato")],
        "fixes": {"note": lines("Si algo falla")[0], "items": [l[2:] for l in lines("Si algo falla")[1:]]},
    }


def library():
    """Biblioteca de prompts. Los marcados «Usado (`X`)» deben salir tal cual de prompts/final/X.txt."""
    groups = []
    for group, body in sections((ROOT / "plantillas/prompts.md").read_text()).items():
        items = []
        for title, b in sections(body, "### ").items():
            f = dict(re.findall(r"^- \*\*(.+?):\*\* (.+)$", b, re.M))
            text = re.search(r"```\n(.*?)```", b, re.S)[1].strip()
            used = re.match(r"Usado \(`(\w+)`\)$", f["Estado"])
            assert not used or text in (YS / f"prompts/final/{used[1]}.txt").read_text(), f"{title}: no coincide con {used[1]}"
            assert not BANNED.search(text), f"{title}: nombra un estudio, director u obra"
            items.append({"title": title, "section": f["Sección"], "when": f["Cuándo"], "status": f["Estado"], "text": text})
        groups.append({"title": group, "items": items})
    return groups


def shot(title, body):
    fields = dict(re.findall(r"^- \*\*(.+?):\*\*\s*(.*)$", body, re.M))
    n, name = title.split(". ", 1)
    return {
        "n": int(n),
        "title": name,
        "why": fields.get("Por qué es bonito", ""),
        "color": fields.get("Color", ""),
        "hex": HEX.findall(fields.get("Color", "")),
        "light": fields.get("Luz", ""),
        "example": fields.get("Ejemplo", ""),
        "prompt": fields.get("Prompt", "").strip("` "),
    }


def board():
    text = (ROOT / "referencias/your_name_visual.md").read_text()
    head = text.partition("## Fuentes")[0]
    top = sections(text)
    shots = [shot(t, b) for t, b in sections(top["1. Tipos de plano de firma"], "### ").items()]
    look = re.search(r"```\n(.*?)```", text, re.S)[1].strip()
    palette, group = [], ""
    for row in re.findall(r"^\|(.+)\|$", top["3. Paleta de color"], re.M):
        cells = [c.strip() for c in row.split("|")]
        if not HEX.search(cells[-1]):
            continue
        group = cells[0].strip("*") or group
        palette.append({"group": group, "use": cells[1], "hex": HEX.search(cells[-1])[1]})
    sources = [l[2:] for l in top["Fuentes (para mirar, no para copiar)"].splitlines() if l.startswith("- ")]
    intro = [l for l in head.splitlines()[1:] if l.strip()]
    return {"intro": intro, "sources": sources, "shots": shots, "look": look, "palette": palette}


def template():
    text = (ROOT / "plantillas/README.md").read_text()
    rows = re.findall(r"^\d+\. ([A-Z ]+): (.+)$", text, re.M)
    return [{"key": k.strip(), "desc": d} for k, d in rows]


FINAL = ["REF_nao", "K_PROLOGUE", "RACE_A", "RACE_B", "K_AFTERMATH", "K_DAWN"]  # orden del corte


def production():
    music = sections((YS / "README.md").read_text())["Música (prompts de IA)"]
    cues = re.findall(r"^\d+\. \*\*(.+?)\*\* \((.+?)\): «(.+)»$", music, re.M)
    return {
        "prompts": [{"name": n, "text": (YS / f"prompts/final/{n}.txt").read_text().strip()} for n in FINAL],
        "cues": [{"name": n, "time": t, "text": x} for n, t, x in cues],
    }


def main():
    data = {"references": references(), "board": board(), "template": template(), "production": production(),
            "tools": tools(), "flow": flow(), "library": library()}
    assert len(data["board"]["shots"]) == 14, "esperaba 14 tipos de plano"
    assert data["board"]["palette"] and data["template"] and data["references"]
    assert len(data["production"]["cues"]) == 5, "esperaba 5 cues de música"
    tools_ = [i for g in data["tools"]["groups"] for i in g["items"]]
    assert len(tools_) == 25, "HERRAMIENTAS.md anuncia 25 herramientas"
    assert all("https://" in i["body"] and len(i["notes"]) == 2 for i in tools_), "cada herramienta lleva enlace, gratis y licencia"
    assert len(data["flow"]["steps"]) == 10 and data["flow"]["cost"]["rows"]
    out = ROOT / "docs/assets/data.js"
    out.write_text("// Generado por docs/build.py. No editar a mano.\nwindow.STUDIO = "
                   + json.dumps(data, ensure_ascii=False, indent=1) + ";\n")
    print(f"ok: {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
