# How the run worked: Q157x4_71_157-4_357

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_71_157-4_357

Page: cote 157-4, scan 357. Written by tools/done.py from out/progress.log, 2026-12-03 16:06:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:55:15 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=22
2026-12-03 15:57:09 UTC  CROP  P03 P03_c01.jpg scan_box=416,536,519,616 size=700x544
2026-12-03 15:57:10 UTC  CROP  P04 P04_c01.jpg scan_box=1089,488,1413,572 size=700x181
2026-12-03 15:57:10 UTC  CROP  P06 P06_c01.jpg scan_box=1419,653,1532,737 size=700x520
2026-12-03 15:57:10 UTC  CROP  P08 P08_c01.jpg scan_box=278,1058,445,1145 size=700x365
2026-12-03 15:57:10 UTC  CROP  P12 P12_c01.jpg scan_box=824,1212,991,1305 size=700x390
2026-12-03 15:57:10 UTC  CROP  P15 P15_c01.jpg scan_box=539,1305,1239,1444 size=700x139 on=G03
2026-12-03 15:57:11 UTC  CROP  P16 P16_c01.jpg scan_box=895,1428,1058,1539 size=700x477
2026-12-03 15:57:11 UTC  CROP  P16 P16_c02.jpg scan_box=1160,1401,1610,1532 size=700x204
2026-12-03 15:57:11 UTC  CROP  P18 P18_c01.jpg scan_box=667,1551,779,1617 size=700x412
2026-12-03 15:57:11 UTC  CROP  P20 P20_c01.jpg scan_box=1025,1504,1492,1649 size=700x217
2026-12-03 15:58:03 UTC  READINGS  places=8 letters=8 seen_sha256=821240f673bb929a5f3959345e5bc43f84d31ce554a3c316aa22b597152ccf64
2026-12-03 15:59:14 UTC  CROP  P02 P02_c01.jpg scan_box=1101,396,1201,482 size=700x602
2026-12-03 15:59:50 UTC  APPLY  places=8 changed=7 page_sha256=29b93bff10ab17fb354011dadb17fd477be0f69e37279afd2e0fe9a47c188128 answers_sha256=e00fae4a5b163b4e937a12e31666cc83096cd0304ed2bbffbb131b842aa25962 unknown_commands=0
2026-12-03 15:59:50 UTC  DONE  all conditions hold
2026-12-03 16:06:19 UTC  DONE  all conditions hold
```
