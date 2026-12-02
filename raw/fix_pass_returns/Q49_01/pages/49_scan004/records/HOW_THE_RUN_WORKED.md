# How the run worked: Q49_01_49_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q49_01_49_004

Page: cote 49, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 09:45:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 10 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:00:10 UTC  PLACES  places=25 pictures=5 his=0 placed_by_map=31
2026-12-02 09:01:53 UTC  CROP  P02 P02_c01.jpg scan_box=336,185,510,250 size=700x261
2026-12-02 09:01:53 UTC  CROP  P03 P03_c01.jpg scan_box=1037,191,1313,271 size=700x203
2026-12-02 09:01:53 UTC  CROP  P04 P04_c01.jpg scan_box=524,271,736,377 size=700x350
2026-12-02 09:01:53 UTC  CROP  P05 P05_c01.jpg scan_box=458,396,835,486 size=700x167
2026-12-02 09:01:53 UTC  CROP  P05 P05_c02.jpg scan_box=1520,415,1688,514 size=700x413
2026-12-02 09:01:54 UTC  CROP  P07 P07_c01.jpg scan_box=821,586,885,636 size=700x547
2026-12-02 09:01:54 UTC  CROP  P08 P08_c01.jpg scan_box=961,583,1119,648 size=700x288
2026-12-02 09:01:54 UTC  CROP  P10 P10_c01.jpg scan_box=1114,663,1509,746 size=700x147
2026-12-02 09:01:54 UTC  CROP  P12 P12_c01.jpg scan_box=1293,799,1664,886 size=700x164
2026-12-02 09:01:54 UTC  CROP  P13 P13_c01.jpg scan_box=1274,861,1604,949 size=700x187
2026-12-02 09:01:55 UTC  CROP  P14 P14_c01.jpg scan_box=1261,964,1572,1021 size=700x128
2026-12-02 09:01:55 UTC  CROP  P15 P15_c01.jpg scan_box=1313,942,1458,997 size=700x266
2026-12-02 09:01:55 UTC  CROP  P16 P16_c01.jpg scan_box=1445,944,1665,1013 size=700x220
2026-12-02 09:01:56 UTC  CROP  P17 P17_c01.jpg scan_box=1103,1037,1192,1110 size=700x574
2026-12-02 09:01:56 UTC  CROP  P18 P18_c01.jpg scan_box=1425,1048,1501,1105 size=700x525
2026-12-02 09:01:56 UTC  CROP  P19 P19_c01.jpg scan_box=400,1143,460,1212 size=609x700
2026-12-02 09:01:56 UTC  CROP  P21 P21_c01.jpg scan_box=1314,1128,1418,1191 size=700x424
2026-12-02 09:01:57 UTC  CROP  P22 P22_c01.jpg scan_box=1541,1133,1642,1191 size=700x402
2026-12-02 09:01:57 UTC  CROP  P25 P25_c01.jpg scan_box=406,1232,835,1313 size=700x132
2026-12-02 09:01:57 UTC  CROP  P26 P26_c01.jpg scan_box=1205,1627,1464,1703 size=700x205
2026-12-02 09:01:58 UTC  CROP  P28 P28_c01.jpg scan_box=1164,1716,1298,1778 size=700x324
2026-12-02 09:01:58 UTC  CROP  P29 P29_c01.jpg scan_box=1315,1719,1482,1787 size=700x285
2026-12-02 09:01:58 UTC  CROP  P30 P30_c01.jpg scan_box=903,1810,967,1864 size=700x591
2026-12-02 09:01:58 UTC  CROP  P31 P31_c01.jpg scan_box=963,1812,1035,1858 size=700x447
2026-12-02 09:01:58 UTC  CROP  P32 P32_c01.jpg scan_box=3,948,373,1306 size=700x677 on=page.jpg
2026-12-02 09:01:59 UTC  CROP  P32 P32_c02.jpg scan_box=3,1275,369,1634 size=700x687 on=page.jpg
2026-12-02 09:04:08 UTC  READINGS  places=25 letters=49 seen_sha256=65f59b15350839be66bf96d5f80217f254808133f5f699604312dd0bf0b3238b
2026-12-02 09:06:33 UTC  CROP  P16 P16_c02.jpg scan_box=399,1051,557,1116 size=700x288 on=G03
2026-12-02 09:06:33 UTC  CROP  P25 P25_c02.jpg scan_box=1129,1234,1235,1273 size=700x258
2026-12-02 09:06:33 UTC  CROP  P05 P05_c03.jpg scan_box=1525,433,1583,499 size=615x700
2026-12-02 09:08:49 UTC  APPLY  places=25 changed=13 page_sha256=58232e8e7b9f6cccb428387ee011a11d8f855ace6925571fa3ae9bec5a52a9a3 answers_sha256=8e9d9266ba04a12283578b5b2eb4d8737e9e3260d8063b0fb3678a62d2783aed unknown_commands=0
2026-12-02 09:08:49 UTC  DONE  all conditions hold
2026-12-02 09:44:06 UTC  DONE  all conditions hold
2026-12-02 09:45:20 UTC  DONE  all conditions hold
```
