# How the run worked: Q132_02_132_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q132_02_132_008

Page: cote 132, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 12:38:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 14 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:58:42 UTC  PLACES  places=22 pictures=7 his=0 placed_by_map=31
2026-12-02 12:00:37 UTC  CROP  P01 P01_c01.jpg scan_box=385,40,442,109 size=578x700
2026-12-02 12:00:37 UTC  CROP  P01 P01_c02.jpg scan_box=862,50,985,103 size=700x302
2026-12-02 12:00:37 UTC  CROP  P03 P03_c01.jpg scan_box=383,244,477,313 size=700x514
2026-12-02 12:00:37 UTC  CROP  P04 P04_c01.jpg scan_box=623,304,735,386 size=700x512
2026-12-02 12:00:37 UTC  CROP  P05 P05_c01.jpg scan_box=575,498,684,559 size=700x392
2026-12-02 12:00:38 UTC  CROP  P06 P06_c01.jpg scan_box=640,573,697,622 size=700x602
2026-12-02 12:00:38 UTC  CROP  P10 P10_c01.jpg scan_box=1102,674,1394,747 size=700x175
2026-12-02 12:00:38 UTC  CROP  P11 P11_c01.jpg scan_box=251,802,375,875 size=700x412
2026-12-02 12:00:38 UTC  CROP  P12 P12_c01.jpg scan_box=369,794,532,858 size=700x275
2026-12-02 12:00:39 UTC  CROP  P13 P13_c01.jpg scan_box=714,765,783,815 size=700x507
2026-12-02 12:00:39 UTC  CROP  P15 P15_c01.jpg scan_box=1052,879,1229,960 size=700x320
2026-12-02 12:00:39 UTC  CROP  P16 P16_c01.jpg scan_box=303,1023,470,1088 size=700x272
2026-12-02 12:00:39 UTC  CROP  P17 P17_c01.jpg scan_box=688,1052,1059,1142 size=700x170
2026-12-02 12:00:39 UTC  CROP  P18 P18_c01.jpg scan_box=734,1220,923,1266 size=700x170
2026-12-02 12:00:40 UTC  CROP  P19 P19_c01.jpg scan_box=732,1344,852,1432 size=700x513
2026-12-02 12:00:40 UTC  CROP  P20 P20_c01.jpg scan_box=629,1467,809,1590 size=700x478
2026-12-02 12:00:40 UTC  CROP  P21 P21_c01.jpg scan_box=1033,1674,1478,1744 size=700x110
2026-12-02 12:00:40 UTC  CROP  P23 P23_c01.jpg scan_box=858,1829,1171,1895 size=700x148
2026-12-02 12:00:40 UTC  CROP  P25 P25_c01.jpg scan_box=1119,1960,1218,2032 size=700x509
2026-12-02 12:00:41 UTC  CROP  P26 P26_c01.jpg scan_box=1300,1922,1574,2028 size=700x271
2026-12-02 12:00:41 UTC  CROP  P29 P29_c01.jpg scan_box=620,2114,748,2179 size=700x355
2026-12-02 12:00:41 UTC  CROP  P29 P29_c02.jpg scan_box=925,2219,1409,2272 size=700x77
2026-12-02 12:00:41 UTC  CROP  P31 P31_c01.jpg scan_box=1056,2256,1118,2306 size=700x565
2026-12-02 12:01:35 UTC  READINGS  places=22 letters=44 seen_sha256=2fc85ac19b587a2bab19aebf1235c57289443b9f8aee5da632e6de3e6f7b8ca8
2026-12-02 12:03:11 UTC  CROP  P29 P29_c03.jpg scan_box=923,2187,1416,2255 size=700x97
2026-12-02 12:04:46 UTC  APPLY  places=22 changed=7 page_sha256=f5dc6193652c5c848b315bc936c7e1f01f1cc88eef8e5fe86017b01970e5acca answers_sha256=5f457f20b00a919024622d4d6d1731dc2d1e66c862be000131e845a28a7c3481 unknown_commands=0
2026-12-02 12:04:46 UTC  DONE  all conditions hold
2026-12-02 12:38:13 UTC  DONE  all conditions hold
```
