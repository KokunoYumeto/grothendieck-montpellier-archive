# How the run worked: Q34_04_34_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q34_04_34_006

Page: cote 34, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 12:06:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 9 |
| low | 11 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 13 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:40:13 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=31
2026-12-02 11:41:24 UTC  CROP  P02 P02_c01.jpg scan_box=700,119,1089,199 size=700x144
2026-12-02 11:41:25 UTC  CROP  P04 P04_c01.jpg scan_box=1098,529,1196,613 size=700x600
2026-12-02 11:41:25 UTC  CROP  P07 P07_c01.jpg scan_box=244,736,455,794 size=700x192
2026-12-02 11:41:25 UTC  CROP  P08 P08_c01.jpg scan_box=758,697,921,771 size=700x318
2026-12-02 11:41:25 UTC  CROP  P09 P09_c01.jpg scan_box=963,690,1053,760 size=700x544
2026-12-02 11:41:25 UTC  CROP  P10 P10_c01.jpg scan_box=670,778,750,848 size=700x612
2026-12-02 11:41:26 UTC  CROP  P11 P11_c01.jpg scan_box=785,766,1157,853 size=700x164
2026-12-02 11:41:26 UTC  CROP  P12 P12_c01.jpg scan_box=260,891,376,972 size=700x489
2026-12-02 11:41:26 UTC  CROP  P13 P13_c01.jpg scan_box=384,869,497,960 size=700x564
2026-12-02 11:41:26 UTC  CROP  P14 P14_c01.jpg scan_box=719,865,798,954 size=621x700
2026-12-02 11:41:26 UTC  CROP  P16 P16_c01.jpg scan_box=592,1027,860,1110 size=700x217
2026-12-02 11:41:27 UTC  CROP  P16 P16_c02.jpg scan_box=605,1089,940,1191 size=700x213
2026-12-02 11:41:27 UTC  CROP  P17 P17_c01.jpg scan_box=505,1178,813,1236 size=700x132
2026-12-02 11:41:27 UTC  CROP  P20 P20_c01.jpg scan_box=519,1367,628,1413 size=700x295
2026-12-02 11:41:27 UTC  CROP  P21 P21_c01.jpg scan_box=692,1350,771,1396 size=700x408
2026-12-02 11:41:28 UTC  CROP  P23 P23_c01.jpg scan_box=259,1435,356,1515 size=700x577
2026-12-02 11:41:28 UTC  CROP  P25 P25_c01.jpg scan_box=662,1447,894,1548 size=700x305
2026-12-02 11:41:28 UTC  CROP  P26 P26_c01.jpg scan_box=260,1524,350,1584 size=700x467
2026-12-02 11:41:28 UTC  CROP  P28 P28_c01.jpg scan_box=933,1493,1068,1557 size=700x332
2026-12-02 11:41:28 UTC  CROP  P31 P31_c01.jpg scan_box=489,1768,1039,1882 size=700x145
2026-12-02 11:41:28 UTC  CROP  P31 P31_c02.jpg scan_box=1007,1606,1628,1763 size=700x177
2026-12-02 11:41:29 UTC  CROP  P31 P31_c03.jpg scan_box=578,1950,1059,2048 size=700x143
2026-12-02 11:42:33 UTC  CROP  P27 P27_c01.jpg scan_box=384,1492,742,1572 size=700x156
2026-12-02 11:42:33 UTC  CROP  P31 P31_c04.jpg scan_box=270,1734,868,1802 size=700x80
2026-12-02 11:43:42 UTC  READINGS  places=22 letters=43 seen_sha256=b9c4161b8f067660fca5144f2d64e806286677d6f79805ce6183c5780a1f7dd5
2026-12-02 11:45:28 UTC  CROP  X01 X01_c01.jpg scan_box=994,464,1067,534 size=700x671 on=G02
2026-12-02 11:45:55 UTC  CROP  X02 X02_c01.jpg scan_box=408,807,485,873 size=700x600 on=G02
2026-12-02 11:47:23 UTC  APPLY  places=22 changed=8 page_sha256=e759c3dfe87480bb0b5bd330f67aa4fdf216e585e901fe44184dba929356eda5 answers_sha256=ecdae0f4bede323f5f23442645bcc4af8dad2c77ffc976ff6240ca2710dca91a unknown_commands=0
2026-12-02 11:47:23 UTC  DONE  all conditions hold
2026-12-02 12:06:54 UTC  DONE  all conditions hold
```
