# How the run worked: Q142s_13_142_103

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_13_142_103

Page: cote 142, scan 103. Written by tools/done.py from out/progress.log, 2026-12-02 16:36:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 1 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:26:18 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=21
2026-12-02 16:28:06 UTC  CROP  P10 P10_c01.jpg scan_box=839,829,1147,954 size=700x284
2026-12-02 16:28:06 UTC  CROP  P11 P11_c01.jpg scan_box=812,903,1113,1016 size=700x263
2026-12-02 16:28:06 UTC  CROP  P14 P14_c01.jpg scan_box=1224,1130,1602,1244 size=700x211
2026-12-02 16:28:06 UTC  CROP  P16 P16_c01.jpg scan_box=1352,1228,1607,1396 size=700x461
2026-12-02 16:28:06 UTC  CROP  P17 P17_c01.jpg scan_box=526,1450,824,1580 size=700x305
2026-12-02 16:28:06 UTC  CROP  P19 P19_c01.jpg scan_box=586,1631,1062,1742 size=700x163
2026-12-02 16:28:07 UTC  CROP  P19 P19_c02.jpg scan_box=1068,1596,1329,1719 size=700x330
2026-12-02 16:28:07 UTC  CROP  P20 P20_c01.jpg scan_box=725,1784,921,1917 size=700x475
2026-12-02 16:28:07 UTC  CROP  P21 P21_c01.jpg scan_box=688,2198,904,2327 size=700x418 on=G05
2026-12-02 16:28:07 UTC  CROP  P22 P22_c01.jpg scan_box=37,913,288,1144 size=700x644 on=G02
2026-12-02 16:29:00 UTC  READINGS  places=8 letters=8 seen_sha256=3f045142d77522626260a3f05378013ecb6856663448381775405f60befb2aaa
2026-12-02 16:29:42 UTC  CROP  X01 X01_c01.jpg scan_box=1119,198,1299,244 size=700x179 on=G01
2026-12-02 16:31:19 UTC  APPLY  places=8 changed=4 page_sha256=ded3798c59a6e1359570e137d2572279a358baea630c02fcf40074171f7d2376 answers_sha256=f915f8d26e5c22a51a72766d40fdefef9afe1caad03511f4d59f711024f135af unknown_commands=0
2026-12-02 16:31:20 UTC  DONE  all conditions hold
2026-12-02 16:36:42 UTC  DONE  all conditions hold
```
