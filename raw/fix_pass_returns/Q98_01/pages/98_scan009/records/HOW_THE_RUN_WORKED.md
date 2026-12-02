# How the run worked: Q98_01_98_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q98_01_98_009

Page: cote 98, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 10:11:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:47:29 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=12
2026-12-02 09:48:32 UTC  CROP  P01 P01_c01.jpg scan_box=360,300,610,435 size=700x378
2026-12-02 09:48:32 UTC  CROP  P02 P02_c01.jpg scan_box=1098,233,1404,316 size=700x190
2026-12-02 09:48:33 UTC  CROP  P02 P02_c02.jpg scan_box=1161,317,1426,449 size=700x349
2026-12-02 09:48:33 UTC  CROP  P03 P03_c01.jpg scan_box=607,538,959,680 size=700x282 on=page.jpg
2026-12-02 09:48:33 UTC  CROP  P04 P04_c01.jpg scan_box=601,698,830,765 size=700x205
2026-12-02 09:48:33 UTC  CROP  P05 P05_c01.jpg scan_box=652,750,937,849 size=700x243
2026-12-02 09:48:33 UTC  CROP  P06 P06_c01.jpg scan_box=609,876,1017,962 size=700x148
2026-12-02 09:48:33 UTC  CROP  P06 P06_c02.jpg scan_box=622,970,1029,1125 size=700x267
2026-12-02 09:48:34 UTC  CROP  P08 P08_c01.jpg scan_box=352,1413,624,1521 size=700x278
2026-12-02 09:48:34 UTC  CROP  P08 P08_c02.jpg scan_box=679,1415,979,1490 size=700x175
2026-12-02 09:48:34 UTC  CROP  P09 P09_c01.jpg scan_box=290,1553,658,1615 size=700x118
2026-12-02 09:48:34 UTC  CROP  P10 P10_c01.jpg scan_box=1184,1510,1584,1589 size=700x138
2026-12-02 09:48:34 UTC  CROP  P12 P12_c01.jpg scan_box=561,1831,908,1967 size=700x274
2026-12-02 09:48:34 UTC  CROP  P12 P12_c02.jpg scan_box=915,1819,1298,1949 size=700x238
2026-12-02 09:48:35 UTC  CROP  P12 P12_c03.jpg scan_box=1302,1821,1556,1938 size=700x322
2026-12-02 09:49:35 UTC  CROP  P13 P13_c01.jpg scan_box=1115,534,1260,664 size=700x628 on=page.jpg
2026-12-02 09:49:35 UTC  CROP  P14 P14_c01.jpg scan_box=1092,693,1629,820 size=700x166 on=G02
2026-12-02 09:49:35 UTC  CROP  P15 P15_c01.jpg scan_box=1282,1242,1651,1334 size=700x175 on=G03
2026-12-02 09:50:11 UTC  CROP  P12 P12_c04.jpg scan_box=952,1874,1081,1933 size=700x320
2026-12-02 09:50:49 UTC  READINGS  places=13 letters=23 seen_sha256=9f1a676afbe90e9b51d57aee7d6a3fb2c868ef1081649b668262e96f03503793
2026-12-02 09:52:50 UTC  CROP  X01 X01_c01.jpg scan_box=1257,1305,1663,1390 size=700x147 on=G03
2026-12-02 09:54:01 UTC  APPLY  places=13 changed=8 page_sha256=98a582cc25d3cbd9800baf4f191f1dc70106516ca3a7c5893dfa5b49c59b9435 answers_sha256=4a9fb709e333127ccd198c1bc47b51a9312cf45b832c4fc01936ce4a9a0426dc unknown_commands=0
2026-12-02 09:54:01 UTC  DONE  all conditions hold
2026-12-02 10:11:20 UTC  DONE  all conditions hold
```
