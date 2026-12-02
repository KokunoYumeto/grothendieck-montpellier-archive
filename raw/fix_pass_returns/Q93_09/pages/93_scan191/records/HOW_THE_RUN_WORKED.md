# How the run worked: Q93_09_93_191

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_09_93_191

Page: cote 93, scan 191. Written by tools/done.py from out/progress.log, 2026-12-02 12:13:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:06:14 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=31
2026-12-02 12:07:10 UTC  CROP  P01 P01_c01.jpg scan_box=592,77,764,160 size=700x338
2026-12-02 12:07:11 UTC  CROP  P02 P02_c01.jpg scan_box=825,114,1111,230 size=700x284
2026-12-02 12:07:11 UTC  CROP  P02 P02_c02.jpg scan_box=1135,132,1227,227 size=678x700
2026-12-02 12:07:12 UTC  CROP  P03 P03_c01.jpg scan_box=1444,157,1672,231 size=700x227
2026-12-02 12:07:12 UTC  CROP  P04 P04_c01.jpg scan_box=557,325,628,385 size=700x592
2026-12-02 12:07:13 UTC  CROP  P05 P05_c01.jpg scan_box=873,330,943,387 size=700x570
2026-12-02 12:07:13 UTC  CROP  P06 P06_c01.jpg scan_box=274,426,340,490 size=700x679
2026-12-02 12:07:14 UTC  CROP  P07 P07_c01.jpg scan_box=1300,370,1655,474 size=700x205
2026-12-02 12:07:14 UTC  CROP  P11 P11_c01.jpg scan_box=1255,679,1407,746 size=700x309
2026-12-02 12:07:15 UTC  CROP  P12 P12_c01.jpg scan_box=1412,670,1619,739 size=700x233
2026-12-02 12:07:15 UTC  CROP  P15 P15_c01.jpg scan_box=1387,838,1609,925 size=700x274
2026-12-02 12:07:15 UTC  CROP  P16 P16_c01.jpg scan_box=245,1050,575,1134 size=700x178
2026-12-02 12:07:16 UTC  CROP  P17 P17_c01.jpg scan_box=813,1052,994,1125 size=700x282
2026-12-02 12:07:16 UTC  CROP  P18 P18_c01.jpg scan_box=788,996,1041,1067 size=700x196
2026-12-02 12:07:17 UTC  CROP  P21 P21_c01.jpg scan_box=250,1227,425,1332 size=700x420
2026-12-02 12:07:17 UTC  CROP  P23 P23_c01.jpg scan_box=555,1302,729,1388 size=700x346
2026-12-02 12:07:18 UTC  CROP  P26 P26_c01.jpg scan_box=404,1514,625,1606 size=700x291
2026-12-02 12:07:18 UTC  CROP  P27 P27_c01.jpg scan_box=676,1578,1183,1677 size=700x137
2026-12-02 12:07:18 UTC  CROP  P28 P28_c01.jpg scan_box=856,1669,1064,1747 size=700x262
2026-12-02 12:07:19 UTC  CROP  P29 P29_c01.jpg scan_box=1334,1661,1651,1745 size=700x185
2026-12-02 12:07:19 UTC  CROP  P33 P33_c01.jpg scan_box=136,1311,224,1494 size=337x700 on=page.jpg
2026-12-02 12:07:53 UTC  CROP  P21 P21_c02.jpg scan_box=1368,1085,1661,1184 size=700x237
2026-12-02 12:07:54 UTC  CROP  X01 X01_c01.jpg scan_box=574,419,768,491 size=700x260 on=G01
2026-12-02 12:08:41 UTC  READINGS  places=20 letters=40 seen_sha256=da919ece7250846a5d53b97837cf7e82f5e4eff18c856e09a8103c632f758f44
2026-12-02 12:10:30 UTC  APPLY  places=20 changed=6 page_sha256=85fd3754f25823e1b7a5cb656d74337028297cb636622d34df1e5d4e68a0949d answers_sha256=4670a0f942ab8f1f3d8147635dc6c57b0e9dd7929d02858f96c640cd016dca04 unknown_commands=0
2026-12-02 12:10:31 UTC  DONE  all conditions hold
2026-12-02 12:13:03 UTC  DONE  all conditions hold
```
