# How the run worked: Q23_12_23_087

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_12_23_087

Page: cote 23, scan 87. Written by tools/done.py from out/progress.log, 2026-12-02 12:08:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 14 |
| low | 6 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:27:35 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=30
2026-12-02 11:29:07 UTC  CROP  P01 P01_c01.jpg scan_box=154,80,355,165 size=700x296
2026-12-02 11:29:07 UTC  CROP  P05 P05_c01.jpg scan_box=1164,202,1339,260 size=700x232
2026-12-02 11:29:07 UTC  CROP  P06 P06_c01.jpg scan_box=856,287,946,345 size=700x451
2026-12-02 11:29:07 UTC  CROP  P08 P08_c01.jpg scan_box=1548,233,1704,340 size=700x480
2026-12-02 11:29:08 UTC  CROP  P09 P09_c01.jpg scan_box=1610,280,1737,344 size=700x353
2026-12-02 11:29:08 UTC  CROP  P13 P13_c01.jpg scan_box=1073,485,1210,564 size=700x404
2026-12-02 11:29:08 UTC  CROP  P14 P14_c01.jpg scan_box=1192,476,1445,558 size=700x227
2026-12-02 11:29:08 UTC  CROP  P16 P16_c01.jpg scan_box=666,559,781,668 size=700x663
2026-12-02 11:29:08 UTC  CROP  P17 P17_c01.jpg scan_box=964,555,1324,642 size=700x169
2026-12-02 11:29:08 UTC  CROP  P18 P18_c01.jpg scan_box=447,810,978,925 size=700x152
2026-12-02 11:29:09 UTC  CROP  P18 P18_c02.jpg scan_box=1008,777,1733,915 size=700x133
2026-12-02 11:29:09 UTC  CROP  P19 P19_c01.jpg scan_box=155,886,474,964 size=700x171
2026-12-02 11:29:09 UTC  CROP  P20 P20_c01.jpg scan_box=283,918,769,1041 size=700x177
2026-12-02 11:29:09 UTC  CROP  P20 P20_c02.jpg scan_box=1189,907,1737,1007 size=700x128
2026-12-02 11:29:09 UTC  CROP  P21 P21_c01.jpg scan_box=761,1096,1273,1192 size=700x131
2026-12-02 11:29:09 UTC  CROP  P23 P23_c01.jpg scan_box=189,1219,731,1375 size=700x201
2026-12-02 11:29:10 UTC  CROP  P24 P24_c01.jpg scan_box=779,1256,1326,1385 size=700x165
2026-12-02 11:29:10 UTC  CROP  P25 P25_c01.jpg scan_box=953,1401,1416,1514 size=700x171
2026-12-02 11:29:10 UTC  CROP  P26 P26_c01.jpg scan_box=275,1708,455,1811 size=700x401 on=G04
2026-12-02 11:29:10 UTC  CROP  P27 P27_c01.jpg scan_box=525,1670,640,1781 size=700x676 on=G04
2026-12-02 11:29:10 UTC  CROP  P28 P28_c01.jpg scan_box=649,1661,757,1785 size=610x700 on=G04
2026-12-02 11:29:10 UTC  CROP  P29 P29_c01.jpg scan_box=538,1784,637,1886 size=679x700 on=page.jpg
2026-12-02 11:29:11 UTC  CROP  P30 P30_c01.jpg scan_box=558,1685,747,1886 size=658x700 on=page.jpg
2026-12-02 11:29:11 UTC  CROP  P31 P31_c01.jpg scan_box=1399,1237,1733,1360 size=700x258 on=page.jpg
2026-12-02 11:31:08 UTC  READINGS  places=23 letters=45 seen_sha256=15678b582ff61632ff1be374ae1c14d5e0c611a9162b2b7e9fb0b75ee3c601f9
2026-12-02 11:33:39 UTC  CROP  P21 P21_c02.jpg scan_box=1038,1112,1195,1192 size=700x357
2026-12-02 11:35:18 UTC  CROP  P31 P31_c02.jpg scan_box=1049,409,1185,789 size=251x700 on=G03
2026-12-02 11:35:19 UTC  CROP  P31 P31_c03.jpg scan_box=699,1334,890,1807 size=283x700 on=G04
2026-12-02 11:35:19 UTC  CROP  P31 P31_c04.jpg scan_box=908,1545,1137,1845 size=534x700 on=G04
2026-12-02 11:37:42 UTC  APPLY  places=23 changed=7 page_sha256=89075d82ca8068dc8208d7645a18609be3a30719362abe2f5c6a823b14669521 answers_sha256=f0a1b0a71e8548dc5343eacf9de2d4b6ab62e707b8e50ce49992916a5f992c2a unknown_commands=0
2026-12-02 11:37:42 UTC  DONE  all conditions hold
2026-12-02 12:08:11 UTC  DONE  all conditions hold
```
