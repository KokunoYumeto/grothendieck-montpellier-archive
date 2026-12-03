# How the run worked: Q157x2_23_157-2_114

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_23_157-2_114

Page: cote 157-2, scan 114. Written by tools/done.py from out/progress.log, 2026-12-03 15:51:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 4 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:30:59 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=33
2026-12-03 15:32:10 UTC  CROP  P02 P02_c01.jpg scan_box=1192,257,1426,340 size=700x248
2026-12-03 15:32:10 UTC  CROP  P03 P03_c01.jpg scan_box=1442,261,1652,335 size=700x247
2026-12-03 15:32:10 UTC  CROP  P04 P04_c01.jpg scan_box=1011,343,1092,431 size=644x700
2026-12-03 15:32:10 UTC  CROP  P09 P09_c01.jpg scan_box=630,808,738,879 size=700x460
2026-12-03 15:32:11 UTC  CROP  P13 P13_c01.jpg scan_box=807,1193,1067,1295 size=700x275 on=G02
2026-12-03 15:32:11 UTC  CROP  P15 P15_c01.jpg scan_box=465,1434,783,1523 size=700x196
2026-12-03 15:32:11 UTC  CROP  P17 P17_c01.jpg scan_box=1357,1399,1456,1484 size=700x601
2026-12-03 15:32:11 UTC  CROP  P22 P22_c01.jpg scan_box=629,1853,1059,1963 size=700x179 on=G04
2026-12-03 15:32:12 UTC  CROP  P24 P24_c01.jpg scan_box=1307,1784,1606,1889 size=700x246 on=G04
2026-12-03 15:32:12 UTC  CROP  P26 P26_c01.jpg scan_box=1393,1902,1542,1973 size=700x334 on=G04
2026-12-03 15:32:12 UTC  CROP  P30 P30_c01.jpg scan_box=620,2095,932,2202 size=700x240
2026-12-03 15:32:13 UTC  CROP  P31 P31_c01.jpg scan_box=241,2227,515,2326 size=700x253
2026-12-03 15:32:13 UTC  CROP  P32 P32_c01.jpg scan_box=837,2144,1173,2216 size=700x150
2026-12-03 15:33:32 UTC  READINGS  places=13 letters=13 seen_sha256=84def3d1dfaa1257948a82364f00b1286841d5c822b61bee3a95948d5f45a556
2026-12-03 15:35:03 UTC  CROP  P18 P18_c01.jpg scan_box=926,1554,1409,1673 size=700x172
2026-12-03 15:36:28 UTC  APPLY  places=13 changed=11 page_sha256=aa7b52874e95ffcf6ea1c008c4b53f5dc5d9f2470cbfeaae48d6d8df1d5d0d36 answers_sha256=e22886122cbe36cb898d21cd7cea7dc8afc65fbe37926984826bdfc87bd1d1b9 unknown_commands=0
2026-12-03 15:36:29 UTC  DONE  all conditions hold
2026-12-03 15:51:59 UTC  DONE  all conditions hold
```
