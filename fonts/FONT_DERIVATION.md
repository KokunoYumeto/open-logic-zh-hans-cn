# OLP Serif CJK SC and OLP Sans CJK SC

The Chinese text of this translation is set in four fonts in this folder: OLP Serif CJK SC and OLP Sans CJK SC, regular
and bold. They are subsets of Noto Serif CJK SC and Noto Sans CJK SC (Adobe for Google; https://github.com/notofonts/noto-cjk),
renamed so that they are not taken for the full fonts, under the same SIL Open Font License 1.1 (`OFL.txt`). With them in
the repository the translation builds with TeX Live or MiKTeX alone: TeX Live 2026 has neither the Noto CJK fonts nor
the Fandol fonts that the translation named before 22 Dec 2026 (MiKTeX has both). `open-logic-fonts.sty` loads them
by path.

## What they hold

- every character of GB 2312: 7,445 characters, the 6,763 common simplified Chinese characters among them;
- the printable ASCII characters and the block of CJK symbols and punctuation (U+3000 to U+303F);
- every character in the translation's own files (`.tex`, `.sty`, `.bib`, `.cls`, `.cfg`, `.tikz`) that the Noto fonts have.
  On 22 Dec 2026 these files used 1,701 different characters from U+2E80 up, all of them in GB 2312.
  Ten of the characters in the files are not in the Noto fonts, and none of them is set in these fonts: Łłőś stand in
  Latin names (Łukasiewicz, Stanisław Jaśkowski, Kőnig) and are set in the Latin text font, and ℕℚℝℤ⊤⁻ stand only
  in the text of the PDF bookmarks (`\pdfstringdefDisableCommands` in `open-logic-complete.tex`, `open-logic-debug.tex`
  and the two drivers of *Sets, Logic, Computation*), which is not typeset.

Outlines, metrics and hinting are those of the Noto fonts, and so are the OpenType features for the default language and
for Simplified Chinese. Left out are the language systems for Japanese, Korean and traditional Chinese (`JAN`, `KOR`, `ZHT`,
`ZHH`), with the regional forms of the glyphs that only they reach, and the feature `aalt`, a list of alternates for design
programs that no shaper applies.

## Check

A test text, with every character the translation uses and twelve paragraphs of its chapters in all six styles of
`open-logic-fonts.sty` (serif, serif bold, serif italic, sans, sans bold, mono), was set with LuaLaTeX and LuaTeX-ja once
with the full Noto fonts and once with these subsets. The 18 pages, rendered at 110 dpi, are identical pixel for pixel
(22 Dec 2026).

When the translation gains a character, run `python make_fonts.py --check`: it lists the characters the files use that the
fonts lack. Then make the fonts again, as below, and update the hashes here.

## How they are made

    python make_fonts.py SOURCE_DIR

`SOURCE_DIR` holds the four Noto fonts below; here they came from MiKTeX's package `notocjksc`, which carries the files of
the Noto CJK releases. fontTools 4.63.0. The fonts keep the timestamps of their sources, so the same inputs give
the same files.

| Source | Version | SHA-256 |
| --- | --- | --- |
| `NotoSerifCJKsc-Regular.otf` | Version 2.003 | `2a2eae2628df83556c54018c41e20fa532c1b862c5256ae8b3f23feb918d12ca` |
| `NotoSerifCJKsc-Bold.otf` | Version 2.003 | `8af07d4b6c2e82bcc72a30e066eaf295f11b9424f4aad2eaa9fe0e9c3b38fc73` |
| `NotoSansCJKsc-Regular.otf` | Version 2.004 | `2c76254f6fc379fddfce0a7e84fb5385bb135d3e399294f6eeb6680d0365b74b` |
| `NotoSansCJKsc-Bold.otf` | Version 2.004 | `b5f0d1a190a7f9b43c310a8850630af12553df32c4c050543f9059732d9b4c0a` |

| Font | Full name | Characters | Glyphs | SHA-256 |
| --- | --- | --- | --- | --- |
| `OLPSerifCJKsc-Regular.otf` | OLP Serif CJK SC | 7596 | 8262 | `1ce20543661280841024f5ff67202b945de2271721f4160bca025add4e0bab5a` |
| `OLPSerifCJKsc-Bold.otf` | OLP Serif CJK SC Bold | 7596 | 8262 | `b8677d06e58d72ec5e0404f6bfd3b165348cc369f3fc2c502fd99eadeca5768c` |
| `OLPSansCJKsc-Regular.otf` | OLP Sans CJK SC | 7596 | 8261 | `f8cfb52ece15995df736506f02329583c7230be73588bc2bac87944ce16cd982` |
| `OLPSansCJKsc-Bold.otf` | OLP Sans CJK SC Bold | 7596 | 8261 | `590a828218b36d9b3fcf5dee7ae82410caff0df6ec451ef5e96cf5b44ba5684f` |

Made by Claude Opus 5.5 at effort max for the Chinese translation of the Open Logic Project, 22 Dec 2026.
Made again on 22 Dec 2026 (fork 1, Claude Opus 5.5 at effort max) from the same sources, when the bibliography of
published translations (`bib/open-logic-zh.bib`) brought in 槚 (in 朱梧槚).
