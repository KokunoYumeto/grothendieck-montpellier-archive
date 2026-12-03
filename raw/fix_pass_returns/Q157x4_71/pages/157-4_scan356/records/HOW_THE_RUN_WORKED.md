# How the run worked: Q157x4_71_157-4_356

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_71_157-4_356

Page: cote 157-4, scan 356. Written by tools/done.py from out/progress.log, 2026-12-03 16:06:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:50:40 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=21
2026-12-03 15:51:53 UTC  CROP  P01 P01_c01.jpg scan_box=239,247,993,359 size=700x104
2026-12-03 15:51:53 UTC  CROP  P02 P02_c01.jpg scan_box=1032,289,1275,388 size=700x285
2026-12-03 15:51:53 UTC  CROP  P03 P03_c01.jpg scan_box=417,449,508,526 size=700x592
2026-12-03 15:51:54 UTC  CROP  P05 P05_c01.jpg scan_box=824,595,971,690 size=700x452
2026-12-03 15:51:54 UTC  CROP  P06 P06_c01.jpg scan_box=923,688,1380,829 size=700x216 on=G02
2026-12-03 15:51:54 UTC  CROP  P08 P08_c01.jpg scan_box=1258,932,1425,1022 size=700x377
2026-12-03 15:51:55 UTC  CROP  P09 P09_c01.jpg scan_box=1475,916,1661,1022 size=700x399
2026-12-03 15:51:55 UTC  CROP  P10 P10_c01.jpg scan_box=840,1078,975,1159 size=700x420
2026-12-03 15:51:55 UTC  CROP  P12 P12_c01.jpg scan_box=1352,1112,1505,1207 size=700x435
2026-12-03 15:51:55 UTC  CROP  P13 P13_c01.jpg scan_box=284,1336,404,1445 size=700x636
2026-12-03 15:51:56 UTC  CROP  P14 P14_c01.jpg scan_box=771,1265,978,1365 size=700x338
2026-12-03 15:51:56 UTC  CROP  P15 P15_c01.jpg scan_box=1155,1214,1343,1316 size=700x380
2026-12-03 15:51:56 UTC  CROP  P16 P16_c01.jpg scan_box=294,1448,451,1563 size=700x513
2026-12-03 15:51:57 UTC  CROP  P19 P19_c01.jpg scan_box=552,2209,718,2278 size=700x291
2026-12-03 15:53:18 UTC  READINGS  places=12 letters=12 seen_sha256=b8a057d0edabaebc636816e2666c217d0b151e4f1d941d5b26fcb7b22c9cd992
2026-12-03 15:54:11 UTC  CROP  X01 X01_c01.jpg scan_box=301,1550,398,1632 size=700x592 on=G02
2026-12-03 15:54:11 UTC  CROP  X02 X02_c01.jpg scan_box=1016,998,1235,1083 size=700x272 on=G02
2026-12-03 15:55:15 UTC  APPLY  places=12 changed=10 page_sha256=b46a0d91166c91eebcefe99645f7c05d1e20813984c83868a7d33646c12f10d2 answers_sha256=e3ba50b03e210f26f80c5352652b6128f74d03ff850af916f10df75bb678979c unknown_commands=0
2026-12-03 15:55:15 UTC  DONE  all conditions hold
2026-12-03 16:06:18 UTC  DONE  all conditions hold
```
