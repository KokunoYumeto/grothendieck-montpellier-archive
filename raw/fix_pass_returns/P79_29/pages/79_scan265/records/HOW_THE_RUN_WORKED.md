# How the run worked: P79_29_79_265

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_29_79_265

Page: cote 79, scan 265. Written by tools/done.py from out/progress.log, 2026-12-02 08:33:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:01:18 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=14
2026-12-02 08:02:43 UTC  CROP  P01 P01_c01.jpg scan_box=1351,171,1532,271 size=700x387
2026-12-02 08:02:43 UTC  CROP  P01 P01_c02.jpg scan_box=991,539,1230,693 size=700x451
2026-12-02 08:02:44 UTC  CROP  P02 P02_c01.jpg scan_box=1271,681,1645,868 size=700x350
2026-12-02 08:02:44 UTC  CROP  P02 P02_c02.jpg scan_box=302,864,753,958 size=700x146
2026-12-02 08:02:44 UTC  CROP  P04 P04_c01.jpg scan_box=564,1045,913,1161 size=700x233
2026-12-02 08:02:44 UTC  CROP  P05 P05_c01.jpg scan_box=632,1213,1035,1323 size=700x191 on=G03
2026-12-02 08:02:44 UTC  CROP  P06 P06_c01.jpg scan_box=1160,1045,1371,1279 size=631x700 on=G02
2026-12-02 08:02:44 UTC  CROP  P07 P07_c01.jpg scan_box=1014,1101,1164,1191 size=700x420
2026-12-02 08:02:44 UTC  CROP  P07 P07_c02.jpg scan_box=1278,1076,1590,1265 size=700x424 on=G02
2026-12-02 08:02:45 UTC  CROP  P08 P08_c01.jpg scan_box=779,1490,983,1589 size=700x340
2026-12-02 08:02:45 UTC  CROP  P09 P09_c01.jpg scan_box=1121,1543,1243,1646 size=700x591
2026-12-02 08:02:45 UTC  CROP  P10 P10_c01.jpg scan_box=736,1750,953,1859 size=700x352
2026-12-02 08:02:45 UTC  CROP  P12 P12_c01.jpg scan_box=619,1937,979,2028 size=700x177
2026-12-02 08:02:45 UTC  CROP  P14 P14_c01.jpg scan_box=554,2126,1016,2223 size=700x147
2026-12-02 08:02:45 UTC  CROP  P14 P14_c02.jpg scan_box=1053,2080,1364,2173 size=700x209
2026-12-02 08:02:46 UTC  CROP  P15 P15_c01.jpg scan_box=1,612,436,886 size=700x441
2026-12-02 08:03:46 UTC  CROP  P15 P15_c02.jpg scan_box=39,495,418,675 size=700x332
2026-12-02 08:06:00 UTC  READINGS  places=13 letters=26 seen_sha256=545761b577074fd7afbab834b40f4231f5c894b0cc80f120f2f636d4f007db9c
2026-12-02 08:08:05 UTC  APPLY  places=13 changed=3 page_sha256=0d73acf0132d6c0ddfe22d84572390d45a0243210d3a6f1c820c05480f65f64a answers_sha256=6bb5319d35e2e0ff55202109f9a029fb85d78f0234d72100aae4e35be6772563 unknown_commands=0
2026-12-02 08:08:05 UTC  DONE  all conditions hold
2026-12-02 08:28:20 UTC  APPLY  places=13 changed=3 page_sha256=0d73acf0132d6c0ddfe22d84572390d45a0243210d3a6f1c820c05480f65f64a answers_sha256=741194dbdd809c8d43119aa66fe0956f8d72221195c8910a5ce9d508ecd1e601 unknown_commands=0
2026-12-02 08:28:20 UTC  DONE  all conditions hold
2026-12-02 08:33:34 UTC  DONE  all conditions hold
```
