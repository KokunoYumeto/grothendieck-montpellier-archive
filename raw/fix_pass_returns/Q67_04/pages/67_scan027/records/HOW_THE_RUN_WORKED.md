# How the run worked: Q67_04_67_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_04_67_027

Page: cote 67, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 19:52:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:33:33 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=17
2026-12-02 19:34:49 UTC  CROP  P01 P01_c01.jpg scan_box=443,53,878,249 size=700x315
2026-12-02 19:34:49 UTC  CROP  P02 P02_c01.jpg scan_box=696,125,1170,228 size=700x152
2026-12-02 19:34:50 UTC  CROP  P06 P06_c01.jpg scan_box=502,1189,605,1286 size=700x659
2026-12-02 19:34:50 UTC  CROP  P07 P07_c01.jpg scan_box=407,1280,684,1382 size=700x258
2026-12-02 19:34:51 UTC  CROP  P07 P07_c02.jpg scan_box=971,1261,1305,1380 size=700x249
2026-12-02 19:34:51 UTC  CROP  P08 P08_c01.jpg scan_box=160,1397,326,1490 size=700x392
2026-12-02 19:34:52 UTC  CROP  P11 P11_c01.jpg scan_box=623,1467,928,1595 size=700x294
2026-12-02 19:34:52 UTC  CROP  P12 P12_c01.jpg scan_box=913,1473,1142,1591 size=700x361
2026-12-02 19:34:53 UTC  CROP  P13 P13_c01.jpg scan_box=646,1517,992,1598 size=700x164
2026-12-02 19:34:53 UTC  CROP  P14 P14_c01.jpg scan_box=1192,1452,1430,1531 size=700x232
2026-12-02 19:34:54 UTC  CROP  P14 P14_c02.jpg scan_box=1092,1527,1499,1598 size=700x122
2026-12-02 19:34:54 UTC  CROP  P15 P15_c01.jpg scan_box=1223,1574,1414,1639 size=700x238
2026-12-02 19:34:55 UTC  CROP  P16 P16_c01.jpg scan_box=739,1719,1020,1775 size=700x140
2026-12-02 19:34:56 UTC  CROP  P17 P17_c01.jpg scan_box=187,2043,384,2112 size=700x245
2026-12-02 19:34:56 UTC  CROP  P18 P18_c01.jpg scan_box=1007,104,1497,379 size=700x393 on=G01
2026-12-02 19:34:57 UTC  CROP  P04 P04_c01.jpg scan_box=706,501,1166,604 size=700x157 on=G02
2026-12-02 19:37:36 UTC  READINGS  places=13 letters=23 seen_sha256=4468cc1aef8b5e0a41d5372a520782e9d3d862900df529bdfbd73b8003aeff4d
2026-12-02 19:39:36 UTC  CROP  X01 X01_c01.jpg scan_box=890,1085,1096,1176 size=700x309 on=G03
2026-12-02 19:41:23 UTC  APPLY  places=13 changed=9 page_sha256=d6f34bbc90ad466d8aa90a79aecc0284c8fa45ff2f3ace6290bb60b30ce6dfbe answers_sha256=bd30278dc57484cef2e4d4fac833fe28f7a1b822be4e4c55e4f527a28fa62b4c unknown_commands=0
2026-12-02 19:41:23 UTC  DONE  all conditions hold
2026-12-02 19:49:46 UTC  APPLY  places=13 changed=10 page_sha256=1a01cb3b385c029dbe4a185869ba25de16977e9ab9899f06120af58f77020a9c answers_sha256=bd30278dc57484cef2e4d4fac833fe28f7a1b822be4e4c55e4f527a28fa62b4c unknown_commands=0
2026-12-02 19:49:46 UTC  DONE  all conditions hold
2026-12-02 19:52:27 UTC  DONE  all conditions hold
```
