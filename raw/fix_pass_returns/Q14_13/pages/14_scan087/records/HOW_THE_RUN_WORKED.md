# How the run worked: Q14_13_14_087

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_13_14_087

Page: cote 14, scan 87. Written by tools/done.py from out/progress.log, 2026-12-02 13:11:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| PLAIN | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:27:14 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=10
2026-12-02 12:28:19 UTC  CROP  P01 P01_c01.jpg scan_box=150,75,475,163 size=700x190
2026-12-02 12:28:19 UTC  CROP  P02 P02_c01.jpg scan_box=756,78,993,162 size=700x248
2026-12-02 12:28:20 UTC  CROP  P03 P03_c01.jpg scan_box=1148,97,1342,190 size=700x336
2026-12-02 12:28:21 UTC  CROP  P04 P04_c01.jpg scan_box=1302,364,1653,452 size=700x175
2026-12-02 12:28:21 UTC  CROP  P04 P04_c02.jpg scan_box=1171,236,1363,328 size=700x335
2026-12-02 12:28:22 UTC  CROP  P04 P04_c03.jpg scan_box=1256,742,1639,828 size=700x157 on=G03
2026-12-02 12:28:22 UTC  CROP  P05 P05_c01.jpg scan_box=226,997,422,1066 size=700x246
2026-12-02 12:28:23 UTC  CROP  P06 P06_c01.jpg scan_box=409,1062,596,1147 size=700x318
2026-12-02 12:28:23 UTC  CROP  P07 P07_c01.jpg scan_box=207,1157,415,1257 size=700x337 on=G04
2026-12-02 12:28:24 UTC  CROP  P07 P07_c02.jpg scan_box=313,1389,447,1461 size=700x376 on=G04
2026-12-02 12:28:25 UTC  CROP  P08 P08_c01.jpg scan_box=789,1182,1124,1262 size=700x167
2026-12-02 12:28:25 UTC  CROP  P08 P08_c02.jpg scan_box=1029,1300,1323,1512 size=700x505
2026-12-02 12:28:26 UTC  CROP  P09 P09_c01.jpg scan_box=281,1593,508,1671 size=700x241
2026-12-02 12:28:26 UTC  CROP  P10 P10_c01.jpg scan_box=256,1764,407,1839 size=700x348
2026-12-02 12:29:42 UTC  CROP  P07 P07_c03.jpg scan_box=207,1302,328,1381 size=700x457 on=G04
2026-12-02 12:29:44 UTC  CROP  P08 P08_c03.jpg scan_box=778,1297,964,1494 size=661x700
2026-12-02 12:30:46 UTC  READINGS  places=10 letters=19 seen_sha256=bcb3b8d68c2f00b167e63fec36d0a53be72f95b5b8980f5a10ee5b82d9f6fd32
2026-12-02 12:32:53 UTC  APPLY  places=10 changed=2 page_sha256=62dc2b1a1dcfc0b72bb7babba63612d750e0120a7f13b66ebc484a65f8abeab0 answers_sha256=eb35547e7fac56143dc023d8affc6f7557aeb639fefb70c3ebfdf70eb83d4701 unknown_commands=0
2026-12-02 12:32:53 UTC  DONE  all conditions hold
2026-12-02 13:11:49 UTC  DONE  all conditions hold
```
