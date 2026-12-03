# How the run worked: Q157x3_33_157-3_164

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_33_157-3_164

Page: cote 157-3, scan 164. Written by tools/done.py from out/progress.log, 2026-12-03 15:35:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:31:32 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=17
2026-12-03 15:32:28 UTC  CROP  P03 P03_c01.jpg scan_box=664,196,927,307 size=700x295
2026-12-03 15:32:28 UTC  CROP  P04 P04_c01.jpg scan_box=1121,294,1408,393 size=700x241
2026-12-03 15:32:29 UTC  CROP  P06 P06_c01.jpg scan_box=905,460,1288,585 size=700x228
2026-12-03 15:32:29 UTC  CROP  P06 P06_c02.jpg scan_box=1302,455,1526,573 size=700x369
2026-12-03 15:32:29 UTC  CROP  P07 P07_c01.jpg scan_box=649,570,1048,699 size=700x226
2026-12-03 15:32:30 UTC  CROP  P08 P08_c01.jpg scan_box=238,851,355,934 size=700x497
2026-12-03 15:32:30 UTC  CROP  P09 P09_c01.jpg scan_box=628,833,881,918 size=700x235
2026-12-03 15:32:30 UTC  CROP  P10 P10_c01.jpg scan_box=380,1030,689,1127 size=700x220
2026-12-03 15:32:30 UTC  CROP  P13 P13_c01.jpg scan_box=345,1625,466,1704 size=700x457
2026-12-03 15:32:31 UTC  CROP  P15 P15_c01.jpg scan_box=1184,1525,1652,1610 size=700x127
2026-12-03 15:32:31 UTC  CROP  P16 P16_c01.jpg scan_box=252,2159,556,2226 size=700x154
2026-12-03 15:32:31 UTC  CROP  P17 P17_c01.jpg scan_box=760,2076,1050,2186 size=700x266
2026-12-03 15:32:31 UTC  CROP  X01 X01_c01.jpg scan_box=310,545,509,640 size=700x334 on=G01
2026-12-03 15:33:41 UTC  READINGS  places=11 letters=11 seen_sha256=da5f1059e5047e621cfe0ddb9270b35e242ab867cbf5ec59d286673456b53f53
2026-12-03 15:35:28 UTC  APPLY  places=11 changed=12 page_sha256=8b75aa21c3a341f524942c71793916ca58137532892857b9185221cd7581cf4d answers_sha256=e155e76f0a936879e809962e0392b30b8d7d138d51964803ee447b4370cd317f unknown_commands=0
2026-12-03 15:35:28 UTC  DONE  all conditions hold
```
