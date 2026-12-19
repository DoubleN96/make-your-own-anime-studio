#!/usr/bin/env python3
"""Regenera docs/assets/data.js a partir de los markdown del repo. Solo stdlib.

Uso: python3 docs/build.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HEX = re.compile(r"`(#[0-9A-Fa-f]{6})`")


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
    keep = ["Películas / anime", "Directores y estudios", "Banda sonora"]
    return [{"title": k, "items": ref_items(secs[k])} for k in keep if k in secs]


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


YS = ROOT / "produccion/yellow-string"
FINAL = ["REF_nao", "K_PROLOGUE", "RACE_A", "RACE_B", "K_AFTERMATH", "K_DAWN"]  # orden del corte


def production():
    music = sections((YS / "README.md").read_text())["Música (prompts de IA)"]
    cues = re.findall(r"^\d+\. \*\*(.+?)\*\* \((.+?)\): «(.+)»$", music, re.M)
    return {
        "prompts": [{"name": n, "text": (YS / f"prompts/final/{n}.txt").read_text().strip()} for n in FINAL],
        "cues": [{"name": n, "time": t, "text": x} for n, t, x in cues],
    }


def main():
    data = {"references": references(), "board": board(), "template": template(), "production": production()}
    assert len(data["board"]["shots"]) == 14, "esperaba 14 tipos de plano"
    assert data["board"]["palette"] and data["template"] and data["references"]
    assert len(data["production"]["cues"]) == 5, "esperaba 5 cues de música"
    out = ROOT / "docs/assets/data.js"
    out.write_text("// Generado por docs/build.py. No editar a mano.\nwindow.STUDIO = "
                   + json.dumps(data, ensure_ascii=False, indent=1) + ";\n")
    print(f"ok: {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
