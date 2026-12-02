# How the run worked: Q87_02_87_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_02_87_010

Page: cote 87, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 13:30:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 9 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 13 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:50:24 UTC  PLACES  places=19 pictures=7 his=0 placed_by_map=26
2026-12-02 12:52:35 UTC  CROP  P01 P01_c01.jpg scan_box=716,16,1107,137 size=700x217
2026-12-02 12:52:36 UTC  CROP  P03 P03_c01.jpg scan_box=1184,76,1410,137 size=700x189
2026-12-02 12:52:36 UTC  CROP  P05 P05_c01.jpg scan_box=1381,239,1661,306 size=700x168
2026-12-02 12:52:36 UTC  CROP  P06 P06_c01.jpg scan_box=1488,230,1580,293 size=700x479
2026-12-02 12:52:36 UTC  CROP  P07 P07_c01.jpg scan_box=1111,321,1495,395 size=700x135 on=G01
2026-12-02 12:52:37 UTC  CROP  P09 P09_c01.jpg scan_box=895,563,1123,659 size=700x295
2026-12-02 12:52:37 UTC  CROP  P11 P11_c01.jpg scan_box=694,783,1090,878 size=700x168
2026-12-02 12:52:37 UTC  CROP  P12 P12_c01.jpg scan_box=1098,938,1588,1026 size=700x126
2026-12-02 12:52:37 UTC  CROP  P13 P13_c01.jpg scan_box=409,1118,815,1189 size=700x122
2026-12-02 12:52:38 UTC  CROP  P14 P14_c01.jpg scan_box=1421,1080,1501,1159 size=700x691
2026-12-02 12:52:38 UTC  CROP  P15 P15_c01.jpg scan_box=860,1219,1178,1293 size=700x163
2026-12-02 12:52:38 UTC  CROP  P16 P16_c01.jpg scan_box=655,1335,957,1425 size=700x209
2026-12-02 12:52:38 UTC  CROP  P18 P18_c01.jpg scan_box=678,1733,762,1822 size=661x700
2026-12-02 12:52:38 UTC  CROP  P23 P23_c01.jpg scan_box=674,2126,849,2186 size=700x240
2026-12-02 12:52:39 UTC  CROP  P25 P25_c01.jpg scan_box=905,2197,1052,2294 size=700x462
2026-12-02 12:54:46 UTC  READINGS  places=19 letters=38 seen_sha256=474419028bc1e37ef94c1660b5d3c1b61087b823d47ae5c47e3577a84a6db177
2026-12-02 12:56:37 UTC  CROP  P06 P06_c02.jpg scan_box=880,321,985,392 size=700x473
2026-12-02 12:56:37 UTC  CROP  P07 P07_c02.jpg scan_box=649,415,1008,496 size=700x158
2026-12-02 12:56:37 UTC  CROP  X01 X01_c01.jpg scan_box=1294,488,1367,552 size=700x614 on=G02
2026-12-02 12:59:10 UTC  APPLY  places=19 changed=2 page_sha256=c558b7d431388dbf49b0f24344299269a555623baf6572ac4ab52349b555c7d0 answers_sha256=858cce69c4c232c8ac8b2eb53513627ad0a6039dc58446fc72020719fe50172b unknown_commands=0
2026-12-02 12:59:11 UTC  DONE  all conditions hold
2026-12-02 13:30:28 UTC  DONE  all conditions hold
```
