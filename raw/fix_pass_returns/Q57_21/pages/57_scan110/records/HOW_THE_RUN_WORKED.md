# How the run worked: Q57_21_57_110

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_21_57_110

Page: cote 57, scan 110. Written by tools/done.py from out/progress.log, 2026-12-03 15:44:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:35:04 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=16
2026-12-03 15:36:17 UTC  CROP  P02 P02_c01.jpg scan_box=1574,210,1663,324 size=546x700
2026-12-03 15:36:18 UTC  CROP  P02 P02_c02.jpg scan_box=357,341,802,431 size=700x142
2026-12-03 15:36:18 UTC  CROP  P04 P04_c01.jpg scan_box=524,460,689,556 size=700x407
2026-12-03 15:36:18 UTC  CROP  P04 P04_c02.jpg scan_box=709,458,812,573 size=627x700
2026-12-03 15:36:19 UTC  CROP  P06 P06_c01.jpg scan_box=1172,546,1380,634 size=700x296
2026-12-03 15:36:19 UTC  CROP  P09 P09_c01.jpg scan_box=540,1110,1078,1258 size=700x193
2026-12-03 15:36:19 UTC  CROP  P09 P09_c02.jpg scan_box=1053,1105,1666,1234 size=700x147
2026-12-03 15:36:19 UTC  CROP  P09 P09_c03.jpg scan_box=1042,1209,1667,1299 size=700x101
2026-12-03 15:36:20 UTC  CROP  P11 P11_c01.jpg scan_box=829,1414,934,1500 size=700x573
2026-12-03 15:36:20 UTC  CROP  P13 P13_c01.jpg scan_box=1027,1635,1607,1759 size=700x150
2026-12-03 15:36:20 UTC  CROP  P14 P14_c01.jpg scan_box=778,1783,1191,1882 size=700x168
2026-12-03 15:36:20 UTC  CROP  P15 P15_c01.jpg scan_box=1443,1770,1625,1865 size=700x365
2026-12-03 15:36:21 UTC  CROP  P16 P16_c01.jpg scan_box=921,1886,1256,1998 size=700x234
2026-12-03 15:36:21 UTC  CROP  P16 P16_c02.jpg scan_box=1250,1865,1660,1978 size=700x193
2026-12-03 15:36:21 UTC  CROP  P17 P17_c01.jpg scan_box=42,1208,417,1558 size=700x653 on=G03
2026-12-03 15:38:12 UTC  READINGS  places=11 letters=22 seen_sha256=8da968a102ce6dc719080054ed671628ac7435e75ea8a15a851cb15d5a045020
2026-12-03 15:43:18 UTC  APPLY  places=11 changed=8 page_sha256=2885be83433b4439a53deb602c81d0176e37bd183d83d103551fb67278c22183 answers_sha256=a3b87cf5ee536ccfaa6486c2675cc89a87b4f758c669900967df767a27e5f208 unknown_commands=0
2026-12-03 15:43:18 UTC  DONE  all conditions hold
2026-12-03 15:44:07 UTC  DONE  all conditions hold
```
