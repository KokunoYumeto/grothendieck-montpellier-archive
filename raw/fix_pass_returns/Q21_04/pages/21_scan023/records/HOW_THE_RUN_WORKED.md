# How the run worked: Q21_04_21_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q21_04_21_023

Page: cote 21, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 09:46:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 12 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:17:01 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=28
2026-12-02 09:17:51 UTC  CROP  P03 P03_c01.jpg scan_box=550,289,818,399 size=700x287
2026-12-02 09:17:51 UTC  CROP  P04 P04_c01.jpg scan_box=482,403,657,511 size=700x432
2026-12-02 09:17:51 UTC  CROP  P07 P07_c01.jpg scan_box=998,520,1230,617 size=700x293
2026-12-02 09:17:51 UTC  CROP  P10 P10_c01.jpg scan_box=810,789,896,860 size=700x578
2026-12-02 09:17:51 UTC  CROP  P11 P11_c01.jpg scan_box=1245,773,1414,885 size=700x464
2026-12-02 09:17:51 UTC  CROP  P12 P12_c01.jpg scan_box=317,970,500,1081 size=700x425
2026-12-02 09:17:52 UTC  CROP  P13 P13_c01.jpg scan_box=749,966,1030,1066 size=700x249
2026-12-02 09:17:52 UTC  CROP  P15 P15_c01.jpg scan_box=1142,1220,1670,1339 size=700x158 on=page.jpg
2026-12-02 09:17:52 UTC  CROP  P16 P16_c01.jpg scan_box=460,1342,605,1431 size=700x430
2026-12-02 09:17:52 UTC  CROP  P17 P17_c01.jpg scan_box=1163,1354,1277,1423 size=700x424
2026-12-02 09:17:52 UTC  CROP  P18 P18_c01.jpg scan_box=293,1425,596,1571 size=700x337
2026-12-02 09:17:52 UTC  CROP  P19 P19_c01.jpg scan_box=882,1474,1031,1576 size=700x479
2026-12-02 09:17:52 UTC  CROP  P20 P20_c01.jpg scan_box=536,1588,678,1694 size=700x523
2026-12-02 09:17:53 UTC  CROP  P24 P24_c01.jpg scan_box=739,1718,1012,1803 size=700x218
2026-12-02 09:17:53 UTC  CROP  P25 P25_c01.jpg scan_box=1398,1707,1545,1788 size=700x386
2026-12-02 09:17:53 UTC  CROP  P26 P26_c01.jpg scan_box=382,1845,463,1928 size=683x700
2026-12-02 09:17:53 UTC  CROP  P27 P27_c01.jpg scan_box=632,1929,880,2006 size=700x217
2026-12-02 09:17:53 UTC  CROP  P28 P28_c01.jpg scan_box=1169,1926,1264,2020 size=700x693
2026-12-02 09:19:09 UTC  READINGS  places=19 letters=38 seen_sha256=48f7e5ba72d1f3af1751973ea6cc7aac4c8cfac24acaa0cb27b4ed17a25e311b
2026-12-02 09:21:03 UTC  APPLY  places=19 changed=6 page_sha256=77a023d198f293e9a152dfd5bbbe515196fbc143d3ac1cdaa8448a0a1330a350 answers_sha256=9fcabe3ec53470b079c81306e84ded9dec41ed4a82fee06d07f860992080c0d3 unknown_commands=0
2026-12-02 09:21:03 UTC  DONE  all conditions hold
2026-12-02 09:45:30 UTC  DONE  all conditions hold
2026-12-02 09:46:15 UTC  DONE  all conditions hold
```
