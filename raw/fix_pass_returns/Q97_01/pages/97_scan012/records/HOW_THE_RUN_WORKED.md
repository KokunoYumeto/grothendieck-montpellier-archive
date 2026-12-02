# How the run worked: Q97_01_97_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q97_01_97_012

Page: cote 97, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 09:23:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 13 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:12:44 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=37
2026-12-02 09:15:47 UTC  CROP  P01 P01_c01.jpg scan_box=198,77,795,172 size=700x111
2026-12-02 09:15:47 UTC  CROP  P01 P01_c02.jpg scan_box=800,81,1661,170 size=700x72
2026-12-02 09:15:47 UTC  CROP  P02 P02_c01.jpg scan_box=654,166,1031,252 size=700x160
2026-12-02 09:15:47 UTC  CROP  P02 P02_c02.jpg scan_box=587,225,1187,307 size=700x96
2026-12-02 09:15:48 UTC  CROP  P03 P03_c01.jpg scan_box=272,337,765,506 size=700x240
2026-12-02 09:15:48 UTC  CROP  P03 P03_c02.jpg scan_box=748,343,1171,514 size=700x283
2026-12-02 09:15:48 UTC  CROP  P04 P04_c01.jpg scan_box=1180,436,1395,523 size=700x283
2026-12-02 09:15:48 UTC  CROP  P05 P05_c01.jpg scan_box=1209,598,1558,665 size=700x134
2026-12-02 09:15:48 UTC  CROP  P05 P05_c02.jpg scan_box=183,668,491,735 size=700x152
2026-12-02 09:15:48 UTC  CROP  P09 P09_c01.jpg scan_box=954,879,1123,938 size=700x244
2026-12-02 09:15:49 UTC  CROP  P11 P11_c01.jpg scan_box=171,1012,271,1069 size=700x399
2026-12-02 09:15:49 UTC  CROP  P12 P12_c01.jpg scan_box=639,1009,719,1077 size=700x595
2026-12-02 09:15:49 UTC  CROP  P13 P13_c01.jpg scan_box=975,1011,1161,1084 size=700x275
2026-12-02 09:15:49 UTC  CROP  P15 P15_c01.jpg scan_box=714,1161,862,1219 size=700x274
2026-12-02 09:15:49 UTC  CROP  P16 P16_c01.jpg scan_box=165,1223,306,1290 size=700x333
2026-12-02 09:15:49 UTC  CROP  P16 P16_c02.jpg scan_box=537,1225,993,1307 size=700x126
2026-12-02 09:15:49 UTC  CROP  P17 P17_c01.jpg scan_box=415,1284,595,1365 size=700x315
2026-12-02 09:15:50 UTC  CROP  P20 P20_c01.jpg scan_box=1488,1456,1645,1524 size=700x303
2026-12-02 09:15:50 UTC  CROP  P22 P22_c01.jpg scan_box=686,1457,1044,1565 size=700x211
2026-12-02 09:15:50 UTC  CROP  P27 P27_c01.jpg scan_box=501,1624,1325,1714 size=700x76
2026-12-02 09:15:50 UTC  CROP  P32 P32_c01.jpg scan_box=1287,1788,1664,1874 size=700x160
2026-12-02 09:15:50 UTC  CROP  P33 P33_c01.jpg scan_box=165,1856,847,1948 size=700x94
2026-12-02 09:15:50 UTC  CROP  P38 P38_c01.jpg scan_box=27,1251,131,1414 size=447x700 on=G04
2026-12-02 09:15:50 UTC  CROP  P39 P39_c01.jpg scan_box=27,1500,142,1629 size=624x700 on=G04
2026-12-02 09:17:00 UTC  READINGS  places=19 letters=37 seen_sha256=0e5bbd7dd7eca1f58a5675fd8b1732a02bc74f8d79cbadaaa5d0e350346cc5b4
2026-12-02 09:21:15 UTC  APPLY  places=19 changed=4 page_sha256=354dc2626b3f78e1cd752bd269d62a374dfd86eabb65165f590aedd7e9f17a1a answers_sha256=c889999aa0673a65f0e15d60190f294d00d20aabb5af10c94ebb752a7a1405f9 unknown_commands=0
2026-12-02 09:21:15 UTC  DONE  all conditions hold
2026-12-02 09:22:32 UTC  APPLY  places=19 changed=4 page_sha256=354dc2626b3f78e1cd752bd269d62a374dfd86eabb65165f590aedd7e9f17a1a answers_sha256=85d1f50f246f6ff7527a6f44ae5df1fa97dd9891b84b12b2a27e45a70d12e942 unknown_commands=0
2026-12-02 09:22:32 UTC  DONE  all conditions hold
2026-12-02 09:23:44 UTC  DONE  all conditions hold
```
