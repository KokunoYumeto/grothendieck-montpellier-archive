# How the run worked: Q138_01_138_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_01_138_008

Page: cote 138, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 13:21:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:46:29 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=18
2026-12-02 12:47:59 UTC  CROP  P01 P01_c01.jpg scan_box=691,187,1003,346 size=700x357
2026-12-02 12:47:59 UTC  CROP  P03 P03_c01.jpg scan_box=298,552,932,661 size=700x120
2026-12-02 12:48:00 UTC  CROP  P04 P04_c01.jpg scan_box=605,636,1158,758 size=700x154
2026-12-02 12:48:00 UTC  CROP  P05 P05_c01.jpg scan_box=870,774,1353,864 size=700x130
2026-12-02 12:48:01 UTC  CROP  P06 P06_c01.jpg scan_box=678,941,904,1042 size=700x313
2026-12-02 12:48:01 UTC  CROP  P06 P06_c02.jpg scan_box=838,1034,1373,1181 size=700x192
2026-12-02 12:48:02 UTC  CROP  P08 P08_c01.jpg scan_box=935,1334,1304,1446 size=700x212
2026-12-02 12:48:02 UTC  CROP  P11 P11_c01.jpg scan_box=1144,1429,1648,1543 size=700x158
2026-12-02 12:48:03 UTC  CROP  P13 P13_c01.jpg scan_box=1162,1635,1274,1732 size=700x606
2026-12-02 12:48:03 UTC  CROP  P15 P15_c01.jpg scan_box=862,1841,967,1928 size=700x580
2026-12-02 12:48:03 UTC  CROP  P16 P16_c01.jpg scan_box=931,1844,1052,1937 size=700x538
2026-12-02 12:48:04 UTC  CROP  P17 P17_c01.jpg scan_box=327,2055,557,2189 size=700x408
2026-12-02 12:49:53 UTC  READINGS  places=11 letters=22 seen_sha256=56c8a13cba941fb6e99fe11ee8ab8b67c0c4f48eadf5ced921d4728011783d02
2026-12-02 12:53:48 UTC  CROP  P16 P16_c02.jpg scan_box=853,1832,1444,1944 size=700x133
2026-12-02 12:53:48 UTC  CROP  X01 X01_c01.jpg scan_box=753,1953,1062,2060 size=700x242 on=G05
2026-12-02 12:55:33 UTC  APPLY  places=11 changed=4 page_sha256=192d2af403b864f2bf72e96f12f2d5bcfa398f6d2aa9918f99fd27ac79a76592 answers_sha256=f02d55dbaae6fa035740072e7722b2d3a55388fa0b90a443c5a9b81b30f7f4ce unknown_commands=0
2026-12-02 12:55:33 UTC  DONE  all conditions hold
2026-12-02 13:21:37 UTC  DONE  all conditions hold
```
