#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["fonttools[woff]"]
# ///
"""Gera theme/CinemaNoir.css: NeutralFin + ícones Lucide + src/cinema-noir.css.

As fontes são embutidas no arquivo, então o tema não acessa a internet.
"""
import base64
import io
import re
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = Path(__file__).parent
VENDOR = ROOT / "vendor"
# Os códigos do Lucide colidem com os do Material Icons (ambos em U+E000+).
# Deslocados para outro plano, ícones sem versão Lucide caem no Material Icons
# do próprio Jellyfin em vez de mostrar um desenho errado.
SHIFT = 0xF0000


def data_uri(raw):
    return "url(data:font/woff2;base64," + base64.b64encode(raw).decode() + ") format('woff2')"


def lucide_font(codes):
    font = TTFont(VENDOR / "fonts/lucide.ttf", recalcTimestamp=False)
    missing = codes - set(font.getBestCmap())
    if missing:
        raise SystemExit(f"Ícones ausentes na fonte Lucide: {[hex(c) for c in missing]}")
    opts = subset.Options(layout_features=[], flavor="woff2")
    sub = subset.Subsetter(opts)
    sub.populate(unicodes=codes)
    sub.subset(font)
    # O lucide.ttf declara margem esquerda 0 em todos os ícones. Como os contornos
    # são recalculados ao salvar, sem este ajuste eles saem deslocados.
    glyf, hmtx = font["glyf"], font["hmtx"]
    for name in font.getGlyphOrder():
        glyph = glyf[name]
        if glyph.numberOfContours:
            glyph.recalcBounds(glyf)
            hmtx[name] = (hmtx[name][0], glyph.xMin)
    cmap = {c + SHIFT: g for c, g in font.getBestCmap().items()}
    table = subset.ttLib.newTable("cmap")
    table.tableVersion = 0
    from fontTools.ttLib.tables._c_m_a_p import CmapSubtable
    t = CmapSubtable.newSubtable(12)
    t.platformID, t.platEncID, t.language, t.cmap = 3, 10, 0, cmap
    table.tables = [t]
    font["cmap"] = table
    font.flavor = "woff2"
    out = io.BytesIO()
    font.save(out)
    return out.getvalue()


def main():
    base = (VENDOR / "neutralfin.css").read_text()
    base = re.sub(r"@import url\([^)]*\);", "", base)
    base = re.sub(r"@font-face\s*\{[^}]*\}", "", base)
    base = re.sub(r"/\* https://fonts\.googleapis[^*]*\*/", "", base)

    icons = (VENDOR / "jellyfin-lucide.css").read_text()
    icons = re.sub(r'@import url\([^)]*\);', "", icons)
    icons = icons.replace("font-family:lucide!important", 'font-family:lucide,"Material Icons"!important')
    own = (ROOT / "src/cinema-noir.css").read_text()

    codes = set()

    def shift(m):
        code = int(m[1], 16)
        codes.add(code)
        return f'content:"\\{code + SHIFT:x}"'

    icons = re.sub(r'content:\s*"\\(e[0-9a-f]{3})"', shift, icons)
    # Em src/, lucide(e0f9) vira o código deslocado.
    own = re.sub(r"content:\s*lucide\((e[0-9a-f]{3})\)", shift, own)

    fonts = (
        "@font-face{font-family:'Inter';font-weight:100 900;font-style:normal;src:"
        + data_uri((VENDOR / "fonts/inter-latin-wght-normal.woff2").read_bytes()) + "}\n"
        "@font-face{font-family:lucide;src:" + data_uri(lucide_font(codes)) + "}\n"
    )
    head = ("/* Cinema Noir — tema escuro para Jellyfin. GPL-2.0.\n"
            "   Baseado em NeutralFin (KartoffelChipss) e ElegantFin (lscambo13).\n"
            "   Arquivo gerado por build.py: edite src/cinema-noir.css. */\n")
    css = head + fonts + base + "\n" + icons + "\n" + own
    if re.search(r"@import|url\(['\"]?https?:", css):
        raise SystemExit("O CSS final ainda tem recurso remoto.")
    out = ROOT / "theme/CinemaNoir.css"
    out.write_text(css)
    print(f"{out.relative_to(ROOT)}: {len(css.encode()) // 1024} KB, {len(codes)} ícones")


main()
