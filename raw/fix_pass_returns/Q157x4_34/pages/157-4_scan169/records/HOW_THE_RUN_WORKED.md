# How the run worked: Q157x4_34_157-4_169

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_34_157-4_169

Page: cote 157-4, scan 169. Written by tools/done.py from out/progress.log, 2026-12-03 17:18:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:13:21 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=20
2026-12-03 17:14:28 UTC  CROP  P01 P01_c01.jpg scan_box=142,63,248,169 size=700x700
2026-12-03 17:14:28 UTC  CROP  P06 P06_c01.jpg scan_box=682,649,787,731 size=700x547
2026-12-03 17:14:28 UTC  CROP  P07 P07_c01.jpg scan_box=229,774,473,859 size=700x244
2026-12-03 17:14:29 UTC  CROP  P09 P09_c01.jpg scan_box=1309,814,1426,871 size=700x341
2026-12-03 17:14:29 UTC  CROP  P11 P11_c01.jpg scan_box=1139,1142,1276,1283 size=680x700
2026-12-03 17:14:29 UTC  CROP  P12 P12_c01.jpg scan_box=696,1302,821,1382 size=700x448
2026-12-03 17:14:29 UTC  CROP  P14 P14_c01.jpg scan_box=584,1774,722,1847 size=700x370
2026-12-03 17:14:29 UTC  CROP  P18 P18_c01.jpg scan_box=295,1975,368,2071 size=532x700
2026-12-03 17:14:29 UTC  CROP  P19 P19_c01.jpg scan_box=1210,1915,1317,1999 size=700x550
2026-12-03 17:14:30 UTC  CROP  P20 P20_c01.jpg scan_box=1066,2105,1183,2190 size=700x509
2026-12-03 17:15:32 UTC  READINGS  places=10 letters=10 seen_sha256=b3df130eb7ce791434148c8ff42cc8056cfd32304cc94a01eb69417111c16cf1
2026-12-03 17:16:35 UTC  CROP  P12 P12_c02.jpg scan_box=235,1318,659,1410 size=700x152
2026-12-03 17:16:35 UTC  CROP  P03 P03_c01.jpg scan_box=907,139,1070,235 size=700x412
2026-12-03 17:17:40 UTC  CROP  X01 X01_c01.jpg scan_box=698,1304,816,1380 size=700x451 on=G03
2026-12-03 17:18:29 UTC  APPLY  places=10 changed=10 page_sha256=8e4e2e1986707acc15866e93e3c3c40045c111fc00ff22041cafeaf24742bc96 answers_sha256=6b3031647c53454463de134156504b0675a61a8af3ba1ffc104b7d5d3b17e08e unknown_commands=0
2026-12-03 17:18:29 UTC  DONE  all conditions hold
```
