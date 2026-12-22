r"""Makes the Chinese fonts of this translation, or checks them.

    python make_fonts.py SOURCE_DIR        makes the four fonts in this folder from the Noto CJK SC fonts in SOURCE_DIR
    python make_fonts.py --check           lists the characters the translation uses that the fonts in this folder lack

The fonts are OLP Serif CJK SC and OLP Sans CJK SC, regular and bold: subsets of Noto Serif CJK SC 2.003 and Noto Sans
CJK SC 2.004 (Adobe for Google, SIL Open Font License 1.1). They hold every character of GB 2312, the printable ASCII
characters, the block of CJK symbols and punctuation, and every character in the translation's own files (.tex, .sty,
.bib, .cls, .cfg, .tikz) that the Noto fonts have. Outlines, metrics and hinting stay as they are, and so do the OpenType
features for the default language and for Simplified Chinese; left out are the language systems for Japanese, Korean and
traditional Chinese with the regional forms only they reach, and the feature aalt, which no shaper applies. The names
are changed so that the subsets are not taken for the full fonts.
SOURCE_DIR holds NotoSerifCJKsc-Regular.otf, NotoSerifCJKsc-Bold.otf, NotoSansCJKsc-Regular.otf and
NotoSansCJKsc-Bold.otf (MiKTeX's package notocjksc, or the releases of https://github.com/notofonts/noto-cjk).
FONT_DERIVATION.md records the inputs, the outputs and their hashes. Needs fontTools (pip install fonttools).
Written by Claude Opus 5.5 at effort max, 22 Dec 2026.
"""
import hashlib
import sys
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent  # the translation: locale/zh
FONTS = [  # source file, output file, family, style
    ("NotoSerifCJKsc-Regular.otf", "OLPSerifCJKsc-Regular.otf", "OLP Serif CJK SC", "Regular"),
    ("NotoSerifCJKsc-Bold.otf", "OLPSerifCJKsc-Bold.otf", "OLP Serif CJK SC", "Bold"),
    ("NotoSansCJKsc-Regular.otf", "OLPSansCJKsc-Regular.otf", "OLP Sans CJK SC", "Regular"),
    ("NotoSansCJKsc-Bold.otf", "OLPSansCJKsc-Bold.otf", "OLP Sans CJK SC", "Bold"),
]
TYPESET = {".tex", ".sty", ".bib", ".cls", ".cfg", ".tikz"}
# Language systems kept besides each script's default: Simplified Chinese. Those for Japanese, Korean and traditional
# Chinese (JAN, KOR, ZHT, ZHH) only reach the regional forms of the glyphs (feature locl), which this text never asks for
KEEP_LANGUAGES = {"ZHS "}
# aalt lists alternates for design programs; no shaper applies it
DROP_FEATURES = {"aalt"}


def gb2312():
    chars = set()
    for hi in range(0xA1, 0xF8):
        for lo in range(0xA1, 0xFF):
            try:
                chars.add(bytes([hi, lo]).decode("gb2312"))
            except UnicodeDecodeError:
                pass
    return chars


def used():
    chars = set()
    for f in ROOT.rglob("*"):
        if f.is_file() and f.suffix in TYPESET and ".git" not in f.parts:
            chars.update(f.read_text(encoding="utf-8", errors="replace"))
    return {c for c in chars if ord(c) >= 0x20 and c != "\ufffd"}


def wanted():
    return gb2312() | used() | {chr(c) for c in range(0x20, 0x7F)} | {chr(c) for c in range(0x3000, 0x3040)}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def rename(font, family, style):
    ps = family.replace(" ", "").replace("CJKSC", "CJKsc") + "-" + style
    full = family + ("" if style == "Regular" else " " + style)
    version = font["name"].getDebugName(5) or ""
    name = font["name"]
    for i in (1, 2, 3, 4, 6, 16, 17, 21, 22):
        name.removeNames(nameID=i)
    for i, s in ((1, family), (2, style), (3, ps + ";" + version.split(";")[0].replace("Version ", "")), (4, full), (6, ps)):
        name.setName(s, i, 3, 1, 0x409)
        name.setName(s, i, 1, 0, 0)
    cff = font["CFF "].cff
    cff.fontNames = [ps]
    top = cff.topDictIndex[0]
    for key, value in (("FullName", full), ("FamilyName", family)):
        if hasattr(top, key):
            setattr(top, key, value)
    return ps


def keep_languages(font):
    tags = set()
    for t in ("GSUB", "GPOS"):
        if t in font:
            table = font[t].table
            for record in table.ScriptList.ScriptRecord:
                record.Script.LangSysRecord = [r for r in record.Script.LangSysRecord if r.LangSysTag in KEEP_LANGUAGES]
                record.Script.LangSysCount = len(record.Script.LangSysRecord)
            tags |= {r.FeatureTag for r in table.FeatureList.FeatureRecord}
    return sorted(tags - DROP_FEATURES)


def make(source_dir):
    want = wanted()
    for src, out, family, style in FONTS:
        s = Path(source_dir) / src
        font = TTFont(s, recalcTimestamp=False)
        source_name = font["name"].getDebugName(4)
        have = set(font.getBestCmap())
        unicodes = sorted(ord(c) for c in want if ord(c) in have)
        missing = sorted(c for c in want if ord(c) not in have)
        options = subset.Options()
        options.layout_features = keep_languages(font)
        options.name_IDs = ["*"]
        options.name_languages = ["*"]
        options.notdef_outline = True
        options.recalc_timestamp = False
        sub = subset.Subsetter(options=options)
        sub.populate(unicodes=unicodes)
        sub.subset(font)
        ps = rename(font, family, style)
        font["name"].removeNames(nameID=10)
        font["name"].setName("Subset of %s for the Chinese translation of the Open Logic Project: GB 2312 and every "
                             "character the translation uses. Made with fontTools by make_fonts.py; SIL Open Font "
                             "License 1.1." % source_name, 10, 3, 1, 0x409)
        font.save(HERE / out)
        print("%s <- %s: %d characters, %d glyphs, %d bytes; not in the source font: %s" % (
            out, src, len(unicodes), font["maxp"].numGlyphs, (HERE / out).stat().st_size,
            "".join(missing) or "none"))
        print("   source sha256 %s\n   output sha256 %s  (%s)" % (sha(s), sha(HERE / out), ps))


def check():
    need = used()
    bad = False
    for _, out, _, _ in FONTS:
        have = set(TTFont(HERE / out, lazy=True).getBestCmap())
        lack = sorted(c for c in need if ord(c) >= 0x2E80 and ord(c) not in have)
        print(out, "lacks", len(lack), "CJK characters the translation uses", "".join(lack))
        bad = bad or bool(lack)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    if sys.argv[1:] == ["--check"]:
        check()
    elif len(sys.argv) == 2:
        make(sys.argv[1])
    else:
        sys.exit(__doc__)
