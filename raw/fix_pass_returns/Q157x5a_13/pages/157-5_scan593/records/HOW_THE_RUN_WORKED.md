# How the run worked: Q157x5a_13_157-5_593

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_13_157-5_593

Page: cote 157-5, scan 593. Written by tools/done.py from out/progress.log, 2026-12-03 16:37:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |
| kept, on a close-up | 3 |

Changed without a close-up: P01 (none (G01 x0.72)).

## The log

```
2026-12-03 16:23:18 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=14
2026-12-03 16:24:38 UTC  CROP  P02 P02_c01.jpg scan_box=663,196,1008,320 size=700x252
2026-12-03 16:24:38 UTC  CROP  P03 P03_c01.jpg scan_box=532,329,832,453 size=700x289
2026-12-03 16:24:38 UTC  CROP  P04 P04_c01.jpg scan_box=1433,262,1561,324 size=700x339
2026-12-03 16:24:38 UTC  CROP  P05 P05_c01.jpg scan_box=574,672,922,776 size=700x209
2026-12-03 16:24:38 UTC  CROP  P06 P06_c01.jpg scan_box=1401,763,1483,899 size=422x700
2026-12-03 16:24:38 UTC  CROP  P07 P07_c01.jpg scan_box=1113,986,1232,1086 size=700x588
2026-12-03 16:24:39 UTC  CROP  P12 P12_c01.jpg scan_box=605,1753,1130,1899 size=700x195
2026-12-03 16:24:39 UTC  CROP  P12 P12_c02.jpg scan_box=1102,1687,1536,1799 size=700x181
2026-12-03 16:24:39 UTC  CROP  P12 P12_c03.jpg scan_box=230,1859,800,2016 size=700x193
2026-12-03 16:24:39 UTC  CROP  P13 P13_c01.jpg scan_box=956,2074,1083,2160 size=700x474
2026-12-03 16:24:39 UTC  CROP  P14 P14_c01.jpg scan_box=586,2205,766,2320 size=700x447
2026-12-03 16:24:40 UTC  CROP  P14 P14_c02.jpg scan_box=1082,2168,1222,2287 size=700x595
2026-12-03 16:24:40 UTC  CROP  P14 P14_c03.jpg scan_box=1285,2139,1659,2334 size=700x365
2026-12-03 16:24:40 UTC  CROP  P15 P15_c01.jpg scan_box=3,1625,385,1869 size=700x447
2026-12-03 16:24:40 UTC  CROP  P15 P15_c02.jpg scan_box=3,1808,321,2131 size=689x700
2026-12-03 16:27:21 UTC  READINGS  places=11 letters=11 seen_sha256=49eb6725969947bf19352230187e5712e72ed7d585334455fef5a71b67456e14
2026-12-03 16:28:47 UTC  CROP  X01 X01_c01.jpg scan_box=1380,1435,1565,1534 size=700x375 on=G03
2026-12-03 16:29:46 UTC  APPLY  places=11 changed=8 page_sha256=fefaaaba7d401f4c93b8c89673c5487cd34b7506628e525dda6762a36bb1cd95 answers_sha256=3e400fb7e98b46d0d156b9b3b4f33875efffeb314f09af5dd882c86c5694ce01 unknown_commands=0
2026-12-03 16:29:46 UTC  DONE  all conditions hold
2026-12-03 16:37:56 UTC  DONE  all conditions hold
```
