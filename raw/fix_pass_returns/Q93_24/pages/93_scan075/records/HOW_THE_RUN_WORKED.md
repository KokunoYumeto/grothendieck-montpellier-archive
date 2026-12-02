# How the run worked: Q93_24_93_075

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_24_93_075

Page: cote 93, scan 75. Written by tools/done.py from out/progress.log, 2026-12-02 09:12:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:44:29 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=25
2026-12-02 08:45:29 UTC  CROP  P02 P02_c01.jpg scan_box=937,127,1140,194 size=700x231
2026-12-02 08:45:29 UTC  CROP  P07 P07_c01.jpg scan_box=1281,359,1499,439 size=700x257
2026-12-02 08:45:29 UTC  CROP  P08 P08_c01.jpg scan_box=1245,441,1453,513 size=700x242
2026-12-02 08:45:29 UTC  CROP  P11 P11_c01.jpg scan_box=1237,530,1442,599 size=700x236
2026-12-02 08:45:30 UTC  CROP  P13 P13_c01.jpg scan_box=959,803,1088,881 size=700x423
2026-12-02 08:45:30 UTC  CROP  P13 P13_c02.jpg scan_box=1354,806,1430,878 size=700x663
2026-12-02 08:45:30 UTC  CROP  P15 P15_c01.jpg scan_box=403,1136,878,1223 size=700x128
2026-12-02 08:45:30 UTC  CROP  P16 P16_c01.jpg scan_box=859,1246,1018,1321 size=700x330
2026-12-02 08:45:30 UTC  CROP  P18 P18_c01.jpg scan_box=1169,1661,1437,1773 size=700x293
2026-12-02 08:45:30 UTC  CROP  P19 P19_c01.jpg scan_box=435,1812,569,1904 size=700x481
2026-12-02 08:45:30 UTC  CROP  P19 P19_c02.jpg scan_box=876,1818,1180,1898 size=700x184
2026-12-02 08:45:31 UTC  CROP  P20 P20_c01.jpg scan_box=226,1921,368,1995 size=700x365
2026-12-02 08:45:31 UTC  CROP  P21 P21_c01.jpg scan_box=948,1916,1205,1996 size=700x218
2026-12-02 08:45:31 UTC  CROP  P22 P22_c01.jpg scan_box=948,1979,1455,2076 size=700x134
2026-12-02 08:45:31 UTC  CROP  P23 P23_c01.jpg scan_box=760,2097,870,2156 size=700x375
2026-12-02 08:45:31 UTC  CROP  P24 P24_c01.jpg scan_box=360,2148,780,2212 size=700x107
2026-12-02 08:45:31 UTC  CROP  P25 P25_c01.jpg scan_box=998,2149,1203,2205 size=700x191
2026-12-02 08:45:32 UTC  CROP  P26 P26_c01.jpg scan_box=32,1064,310,1313 size=700x627 on=G03
2026-12-02 08:46:34 UTC  READINGS  places=16 letters=32 seen_sha256=0f0f1ebc36bcd7f0542a62bdb6482947b0ceaac3cbab86a7b41f65c3f787300c
2026-12-02 08:48:18 UTC  CROP  P15 P15_c02.jpg scan_box=227,1177,556,1254 size=700x164
2026-12-02 08:48:19 UTC  CROP  P22 P22_c02.jpg scan_box=223,2092,436,2151 size=700x194
2026-12-02 08:48:19 UTC  CROP  P07 P07_c02.jpg scan_box=1180,359,1499,439 size=700x176
2026-12-02 08:50:36 UTC  APPLY  places=16 changed=13 page_sha256=c7ed11d0da9920572ef4813cc126415a93556ac7e3465929453191a43f42e4e4 answers_sha256=028d85732d8d52f463425c2030154daf00173bce0cefbb9282433bc0cc4985f9 unknown_commands=0
2026-12-02 08:50:36 UTC  DONE  all conditions hold
2026-12-02 09:12:29 UTC  DONE  all conditions hold
```
