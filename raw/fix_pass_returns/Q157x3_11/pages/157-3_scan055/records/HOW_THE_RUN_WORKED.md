# How the run worked: Q157x3_11_157-3_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_11_157-3_055

Page: cote 157-3, scan 55. Written by tools/done.py from out/progress.log, 2026-12-03 15:28:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:10:53 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=31
2026-12-03 15:12:01 UTC  CROP  P02 P02_c01.jpg scan_box=1240,43,1619,125 size=700x151
2026-12-03 15:12:01 UTC  CROP  P04 P04_c01.jpg scan_box=595,440,886,509 size=700x166
2026-12-03 15:12:02 UTC  CROP  P05 P05_c01.jpg scan_box=1091,430,1337,494 size=700x182
2026-12-03 15:12:02 UTC  CROP  P07 P07_c01.jpg scan_box=594,796,768,856 size=700x241
2026-12-03 15:12:02 UTC  CROP  P08 P08_c01.jpg scan_box=670,870,782,936 size=700x412
2026-12-03 15:12:02 UTC  CROP  P08 P08_c02.jpg scan_box=916,846,1079,920 size=700x318
2026-12-03 15:12:02 UTC  CROP  P09 P09_c01.jpg scan_box=1151,839,1307,914 size=700x337
2026-12-03 15:12:03 UTC  CROP  P11 P11_c01.jpg scan_box=777,1086,920,1156 size=700x343
2026-12-03 15:12:03 UTC  CROP  P12 P12_c01.jpg scan_box=248,1141,324,1204 size=700x580
2026-12-03 15:12:03 UTC  CROP  P18 P18_c01.jpg scan_box=241,1588,339,1664 size=700x543
2026-12-03 15:12:03 UTC  CROP  P20 P20_c01.jpg scan_box=647,1627,726,1680 size=700x470
2026-12-03 15:12:04 UTC  CROP  P22 P22_c01.jpg scan_box=942,1600,1057,1658 size=700x353
2026-12-03 15:12:04 UTC  CROP  P23 P23_c01.jpg scan_box=1195,1574,1656,1659 size=700x129
2026-12-03 15:12:04 UTC  CROP  P24 P24_c01.jpg scan_box=246,1711,595,1830 size=700x239
2026-12-03 15:12:04 UTC  CROP  P27 P27_c01.jpg scan_box=413,1842,531,1901 size=700x350
2026-12-03 15:12:04 UTC  CROP  P28 P28_c01.jpg scan_box=712,1829,1167,1902 size=700x112
2026-12-03 15:12:05 UTC  CROP  P28 P28_c02.jpg scan_box=642,1927,905,2040 size=700x301
2026-12-03 15:12:05 UTC  CROP  P30 P30_c01.jpg scan_box=586,2106,720,2176 size=700x366
2026-12-03 15:12:05 UTC  CROP  P31 P31_c01.jpg scan_box=818,2270,940,2328 size=700x333
2026-12-03 15:14:12 UTC  READINGS  places=17 letters=17 seen_sha256=409aed464c51d7f4d9c8f14342bc0e0357e46d6f120cb36cba38626aff229f0a
2026-12-03 15:16:15 UTC  CROP  P01 P01_c01.jpg scan_box=357,58,428,108 size=700x493
2026-12-03 15:17:15 UTC  APPLY  places=17 changed=13 page_sha256=3c9c06656e330b9acb2ca170d838cf52bf0c68b31da4fae4969fd1ad33c4c81b answers_sha256=ed40030ff8bcfa2edb1e7f033f61a5f56a0b4349d43305a3e56c6b3b75a70e25 unknown_commands=0
2026-12-03 15:17:15 UTC  DONE  all conditions hold
2026-12-03 15:28:04 UTC  DONE  all conditions hold
```
