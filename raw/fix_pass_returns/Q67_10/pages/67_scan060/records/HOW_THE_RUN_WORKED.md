# How the run worked: Q67_10_67_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_10_67_060

Page: cote 67, scan 60. Written by tools/done.py from out/progress.log, 2026-12-02 13:02:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:43:56 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=14
2026-12-02 12:46:04 UTC  CROP  P01 P01_c01.jpg scan_box=782,26,938,103 size=700x346
2026-12-02 12:46:04 UTC  CROP  P03 P03_c01.jpg scan_box=579,237,996,357 size=700x201
2026-12-02 12:46:05 UTC  CROP  P05 P05_c01.jpg scan_box=241,465,916,578 size=700x117
2026-12-02 12:46:05 UTC  CROP  P06 P06_c01.jpg scan_box=1269,954,1671,1086 size=700x230
2026-12-02 12:46:05 UTC  CROP  P06 P06_c02.jpg scan_box=926,1368,1136,1469 size=700x337
2026-12-02 12:46:06 UTC  CROP  P06 P06_c03.jpg scan_box=613,1499,889,1653 size=700x391
2026-12-02 12:46:06 UTC  CROP  P08 P08_c01.jpg scan_box=901,1772,1096,1861 size=700x319
2026-12-02 12:46:06 UTC  CROP  P09 P09_c01.jpg scan_box=1101,1703,1526,1829 size=700x208
2026-12-02 12:46:06 UTC  CROP  P10 P10_c01.jpg scan_box=882,1878,1039,1972 size=700x419
2026-12-02 12:46:07 UTC  CROP  P11 P11_c01.jpg scan_box=1164,1882,1445,1973 size=700x227
2026-12-02 12:46:07 UTC  CROP  P12 P12_c01.jpg scan_box=1117,1967,1379,2030 size=700x168
2026-12-02 12:46:07 UTC  CROP  P13 P13_c01.jpg scan_box=1324,1951,1610,2034 size=700x203
2026-12-02 12:46:08 UTC  CROP  P14 P14_c01.jpg scan_box=281,2192,530,2287 size=700x267
2026-12-02 12:47:58 UTC  CROP  P13 P13_c02.jpg scan_box=1138,1959,1394,2030 size=700x194
2026-12-02 12:47:58 UTC  CROP  X01 X01_c01.jpg scan_box=739,184,999,280 size=700x258 on=G01
2026-12-02 12:49:01 UTC  READINGS  places=11 letters=22 seen_sha256=78c667c7b03347c91005d134a27afcf02e56e13e097a9b8a05c6c16ecfc641f8
2026-12-02 12:51:41 UTC  CROP  X02 X02_c01.jpg scan_box=1405,1950,1620,2034 size=700x273 on=G03
2026-12-02 12:55:27 UTC  APPLY  places=11 changed=6 page_sha256=d6d914887dc80eb69b5ae7a0350c31badd7598adee97982b83fd32d12a037cf0 answers_sha256=53190b455912042f60521359ae80f0bc2302e675470fc522275009d95b170ed8 unknown_commands=0
2026-12-02 12:55:27 UTC  DONE  all conditions hold
2026-12-02 12:58:28 UTC  DONE  all conditions hold
2026-12-02 13:02:42 UTC  DONE  all conditions hold
```
