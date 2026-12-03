# How the run worked: Q157x3_03_157-3_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_03_157-3_012

Page: cote 157-3, scan 12. Written by tools/done.py from out/progress.log, 2026-12-03 18:15:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:10:43 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=22
2026-12-03 18:11:26 UTC  CROP  P01 P01_c01.jpg scan_box=398,75,521,154 size=700x450
2026-12-03 18:11:27 UTC  CROP  P03 P03_c01.jpg scan_box=916,83,1048,155 size=700x382
2026-12-03 18:11:27 UTC  CROP  P05 P05_c01.jpg scan_box=945,374,1156,443 size=700x229
2026-12-03 18:11:27 UTC  CROP  P11 P11_c01.jpg scan_box=248,1170,408,1239 size=700x302
2026-12-03 18:11:27 UTC  CROP  P13 P13_c01.jpg scan_box=208,1532,479,1641 size=700x282 on=G05
2026-12-03 18:11:28 UTC  CROP  P15 P15_c01.jpg scan_box=239,1756,392,1836 size=700x366
2026-12-03 18:11:28 UTC  CROP  P16 P16_c01.jpg scan_box=910,1692,1027,1782 size=700x538
2026-12-03 18:11:28 UTC  CROP  P19 P19_c01.jpg scan_box=783,1839,913,1900 size=700x328
2026-12-03 18:11:28 UTC  CROP  P20 P20_c01.jpg scan_box=510,1970,635,2103 size=658x700
2026-12-03 18:11:28 UTC  CROP  P20 P20_c02.jpg scan_box=1125,1911,1385,2044 size=700x358
2026-12-03 18:11:29 UTC  CROP  P21 P21_c01.jpg scan_box=393,2082,564,2180 size=700x401
2026-12-03 18:12:20 UTC  CROP  P20 P20_c03.jpg scan_box=247,1995,390,2071 size=700x372
2026-12-03 18:12:20 UTC  CROP  P20 P20_c04.jpg scan_box=611,1932,819,2042 size=700x370
2026-12-03 18:13:20 UTC  READINGS  places=10 letters=10 seen_sha256=d9d5cd2083a1dd387cd70fe0d2fee56288832bbebd4395bed9ed20baad3d338a
2026-12-03 18:15:52 UTC  APPLY  places=10 changed=9 page_sha256=2035a920edae18b2396d76b742b462bf1ec179e356794eb99c5e46a861ed5b1b answers_sha256=e1133093b16505cfd00a904e1ff3f5bd2b55d68097956042ba2fde2f273c5b78 unknown_commands=0
2026-12-03 18:15:52 UTC  DONE  all conditions hold
```
