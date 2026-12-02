# How the run worked: Q119_02_119_250

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_02_119_250

Page: cote 119, scan 250. Written by tools/done.py from out/progress.log, 2026-12-02 19:41:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 5 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 13 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:31:38 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=18
2026-12-02 19:33:04 UTC  CROP  P01 P01_c01.jpg scan_box=349,434,516,485 size=700x214
2026-12-02 19:33:05 UTC  CROP  P04 P04_c01.jpg scan_box=1108,595,1207,641 size=700x325
2026-12-02 19:33:06 UTC  CROP  P05 P05_c01.jpg scan_box=1487,645,1651,696 size=700x218
2026-12-02 19:33:07 UTC  CROP  P06 P06_c01.jpg scan_box=406,690,627,742 size=700x165
2026-12-02 19:33:08 UTC  CROP  P08 P08_c01.jpg scan_box=705,1178,1114,1242 size=700x110
2026-12-02 19:33:08 UTC  CROP  P09 P09_c01.jpg scan_box=310,1218,468,1289 size=700x315
2026-12-02 19:33:09 UTC  CROP  P12 P12_c01.jpg scan_box=379,1543,424,1590 size=670x700
2026-12-02 19:33:09 UTC  CROP  P13 P13_c01.jpg scan_box=1462,1556,1514,1598 size=700x565
2026-12-02 19:33:10 UTC  CROP  P14 P14_c01.jpg scan_box=1451,1546,1530,1594 size=700x425
2026-12-02 19:33:10 UTC  CROP  P15 P15_c01.jpg scan_box=1247,1525,1620,1592 size=700x126
2026-12-02 19:33:11 UTC  CROP  P16 P16_c01.jpg scan_box=695,1663,1127,1744 size=700x131
2026-12-02 19:33:11 UTC  CROP  P17 P17_c01.jpg scan_box=415,1755,625,1840 size=700x283
2026-12-02 19:33:12 UTC  CROP  P18 P18_c01.jpg scan_box=1325,1747,1394,1801 size=700x548
2026-12-02 19:34:45 UTC  READINGS  places=13 letters=26 seen_sha256=8b472f7cb24f613cf4b34dea72a7fded21bc73861000938f53d501452b1d9080
2026-12-02 19:36:57 UTC  APPLY  places=13 changed=8 page_sha256=8c994bb845a770e12c7227818149a07634010884c360781449aca426ddf092ef answers_sha256=a548322e714e3c1ac2001a9330c5ba27071a961a1f68fe401d915636567ee6f6 unknown_commands=0
2026-12-02 19:36:57 UTC  DONE  all conditions hold
2026-12-02 19:41:37 UTC  DONE  all conditions hold
```
