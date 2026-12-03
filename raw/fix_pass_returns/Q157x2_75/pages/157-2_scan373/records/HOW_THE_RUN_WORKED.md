# How the run worked: Q157x2_75_157-2_373

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_75_157-2_373

Page: cote 157-2, scan 373. Written by tools/done.py from out/progress.log, 2026-12-03 15:43:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:37:10 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=23
2026-12-03 15:38:47 UTC  CROP  P01 P01_c01.jpg scan_box=432,187,607,270 size=700x332
2026-12-03 15:38:47 UTC  CROP  P02 P02_c01.jpg scan_box=671,192,831,262 size=700x306
2026-12-03 15:38:48 UTC  CROP  P05 P05_c01.jpg scan_box=1218,401,1277,474 size=566x700
2026-12-03 15:38:48 UTC  CROP  P06 P06_c01.jpg scan_box=689,515,985,588 size=700x173
2026-12-03 15:38:48 UTC  CROP  P09 P09_c01.jpg scan_box=965,908,1190,977 size=700x215
2026-12-03 15:38:48 UTC  CROP  P11 P11_c01.jpg scan_box=1269,984,1585,1102 size=700x261
2026-12-03 15:38:49 UTC  CROP  P13 P13_c01.jpg scan_box=1027,1373,1289,1432 size=700x158
2026-12-03 15:38:49 UTC  CROP  P15 P15_c01.jpg scan_box=392,1581,595,1703 size=700x421
2026-12-03 15:38:50 UTC  CROP  P17 P17_c01.jpg scan_box=1068,1640,1219,1739 size=700x459
2026-12-03 15:38:50 UTC  CROP  P18 P18_c01.jpg scan_box=1306,1627,1384,1706 size=691x700
2026-12-03 15:38:50 UTC  CROP  P19 P19_c01.jpg scan_box=274,2069,511,2187 size=700x349
2026-12-03 15:38:50 UTC  CROP  P19 P19_c02.jpg scan_box=722,2046,870,2175 size=700x610
2026-12-03 15:38:51 UTC  CROP  P22 P22_c01.jpg scan_box=1534,2168,1627,2224 size=700x422
2026-12-03 15:38:51 UTC  CROP  X01 X01_c01.jpg scan_box=1088,1526,1325,1619 size=700x275 on=G03
2026-12-03 15:40:29 UTC  READINGS  places=12 letters=12 seen_sha256=3c78fe72923ec2b6b91a6498935e307189a9d53580d530143c3bc153b7664b5e
2026-12-03 15:43:53 UTC  APPLY  places=12 changed=12 page_sha256=66a1ac4f0038167802b8320de1224bc7ce15d77c4b0ac5c65ca30392d8dec001 answers_sha256=f929b9531131aa3abc2cfb84693d233a122617ba9d80f49512319b78f8b53e19 unknown_commands=0
2026-12-03 15:43:53 UTC  DONE  all conditions hold
```
