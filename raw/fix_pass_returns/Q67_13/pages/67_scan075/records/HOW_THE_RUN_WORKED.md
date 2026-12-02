# How the run worked: Q67_13_67_075

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_13_67_075

Page: cote 67, scan 75. Written by tools/done.py from out/progress.log, 2026-12-02 09:48:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:32:16 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=19
2026-12-02 09:33:34 UTC  CROP  P01 P01_c01.jpg scan_box=1237,176,1547,266 size=700x203
2026-12-02 09:33:34 UTC  CROP  P02 P02_c01.jpg scan_box=1005,396,1187,470 size=700x285
2026-12-02 09:33:35 UTC  CROP  P06 P06_c01.jpg scan_box=1179,816,1461,902 size=700x213
2026-12-02 09:33:35 UTC  CROP  P07 P07_c01.jpg scan_box=1195,868,1668,997 size=700x191
2026-12-02 09:33:35 UTC  CROP  P10 P10_c01.jpg scan_box=585,1524,840,1620 size=700x264
2026-12-02 09:33:35 UTC  CROP  P11 P11_c01.jpg scan_box=1392,1498,1584,1627 size=700x470
2026-12-02 09:33:35 UTC  CROP  P12 P12_c01.jpg scan_box=809,1646,1184,1749 size=700x192
2026-12-02 09:33:35 UTC  CROP  P14 P14_c01.jpg scan_box=940,1836,1180,1970 size=700x391
2026-12-02 09:33:36 UTC  CROP  P16 P16_c01.jpg scan_box=662,1978,719,2067 size=448x700
2026-12-02 09:33:36 UTC  CROP  P17 P17_c01.jpg scan_box=771,2006,923,2087 size=700x373
2026-12-02 09:33:36 UTC  CROP  P18 P18_c01.jpg scan_box=359,2115,666,2203 size=700x201
2026-12-02 09:33:36 UTC  CROP  P19 P19_c01.jpg scan_box=608,2181,1181,2284 size=700x126
2026-12-02 09:34:49 UTC  READINGS  places=13 letters=26 seen_sha256=86d9a11069475764bd7dfae3bf3ba4fc12e0b2747944743c8fd19d5776348dfc
2026-12-02 09:37:05 UTC  CROP  X01 X01_c01.jpg scan_box=524,959,818,1086 size=700x302 on=G02
2026-12-02 09:37:05 UTC  CROP  X02 X02_c01.jpg scan_box=826,1074,985,1183 size=700x480 on=G02
2026-12-02 09:37:05 UTC  CROP  X03 X03_c01.jpg scan_box=919,1258,1099,1389 size=700x509 on=G02
2026-12-02 09:39:12 UTC  APPLY  places=13 changed=5 page_sha256=9067efc42d20dfa7a4d7d7ea797a8f1c3c0f9fa25233a924908ce2af998930ac answers_sha256=7cca43833d183cbc556e9c179cf4a9c619d3fe940f49a0e5cf7da718095c9a2c unknown_commands=0
2026-12-02 09:39:12 UTC  DONE  all conditions hold
2026-12-02 09:43:21 UTC  APPLY  places=13 changed=5 page_sha256=9067efc42d20dfa7a4d7d7ea797a8f1c3c0f9fa25233a924908ce2af998930ac answers_sha256=0e6377f7af7791f6aa7c0aff621c62177a0fbe371a124efdfba1f2b199bea7e5 unknown_commands=0
2026-12-02 09:43:21 UTC  DONE  all conditions hold
2026-12-02 09:48:02 UTC  DONE  all conditions hold
```
