# How the run worked: Q156x9_03_156-9_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_03_156-9_014

Page: cote 156-9, scan 14. Written by tools/done.py from out/progress.log, 2026-12-03 12:40:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:35:57 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=22
2026-12-03 12:36:41 UTC  CROP  P01 P01_c01.jpg scan_box=1121,102,1413,218 size=700x278
2026-12-03 12:36:42 UTC  CROP  P02 P02_c01.jpg scan_box=969,212,1071,283 size=700x487
2026-12-03 12:36:42 UTC  CROP  P03 P03_c01.jpg scan_box=1222,207,1297,282 size=700x700
2026-12-03 12:36:42 UTC  CROP  P04 P04_c01.jpg scan_box=568,307,999,424 size=700x190
2026-12-03 12:36:43 UTC  CROP  P04 P04_c02.jpg scan_box=1382,303,1623,384 size=700x235
2026-12-03 12:36:43 UTC  CROP  P05 P05_c01.jpg scan_box=596,748,1010,857 size=700x184
2026-12-03 12:36:43 UTC  CROP  P05 P05_c02.jpg scan_box=1019,748,1519,844 size=700x134
2026-12-03 12:36:44 UTC  CROP  P06 P06_c01.jpg scan_box=474,892,646,973 size=700x330
2026-12-03 12:36:44 UTC  CROP  P07 P07_c01.jpg scan_box=698,975,789,1042 size=700x515
2026-12-03 12:36:44 UTC  CROP  P08 P08_c01.jpg scan_box=608,1043,1034,1158 size=700x189
2026-12-03 12:36:45 UTC  CROP  P09 P09_c01.jpg scan_box=285,1236,670,1317 size=700x147
2026-12-03 12:36:45 UTC  CROP  P10 P10_c01.jpg scan_box=940,1357,1181,1435 size=700x227
2026-12-03 12:36:46 UTC  CROP  P11 P11_c01.jpg scan_box=329,1510,533,1573 size=700x216
2026-12-03 12:36:46 UTC  CROP  P12 P12_c01.jpg scan_box=573,1462,645,1549 size=579x700
2026-12-03 12:36:46 UTC  CROP  P13 P13_c01.jpg scan_box=697,1458,968,1565 size=700x276
2026-12-03 12:36:47 UTC  CROP  P14 P14_c01.jpg scan_box=1344,1700,1447,1761 size=700x415
2026-12-03 12:36:47 UTC  CROP  P15 P15_c01.jpg scan_box=861,1824,1021,1905 size=700x354
2026-12-03 12:36:47 UTC  CROP  P16 P16_c01.jpg scan_box=568,1890,817,1984 size=700x264
2026-12-03 12:36:48 UTC  CROP  P17 P17_c01.jpg scan_box=1032,1886,1126,1960 size=700x551
2026-12-03 12:36:48 UTC  CROP  P18 P18_c01.jpg scan_box=1259,1963,1560,2037 size=700x172
2026-12-03 12:36:49 UTC  CROP  P19 P19_c01.jpg scan_box=469,2138,676,2255 size=700x396
2026-12-03 12:36:49 UTC  CROP  P19 P19_c02.jpg scan_box=705,2184,1200,2271 size=700x123
2026-12-03 12:36:49 UTC  CROP  P19 P19_c03.jpg scan_box=1287,2090,1665,2214 size=700x230
2026-12-03 12:36:50 UTC  CROP  P20 P20_c01.jpg scan_box=454,2296,575,2348 size=700x301
2026-12-03 12:36:50 UTC  CROP  P21 P21_c01.jpg scan_box=761,2265,882,2342 size=700x445
2026-12-03 12:36:50 UTC  CROP  P22 P22_c01.jpg scan_box=1485,2269,1566,2329 size=700x519
2026-12-03 12:38:03 UTC  READINGS  places=22 letters=43 seen_sha256=ff61aec5642cfeabce71ff06067880c67db6aec666ab054cf1d0360207091e41
2026-12-03 12:40:34 UTC  APPLY  places=22 changed=8 page_sha256=a0a1f6d4c8f2705a9f8683a84e0bea453dd153606a66377e485a4834b58aec59 answers_sha256=ced52cf913b790d7ea7e0742537c35be0926220344667dfc7c4fc7e1b7bae9f5 unknown_commands=0
2026-12-03 12:40:34 UTC  DONE  all conditions hold
```
