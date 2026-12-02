# How the run worked: Q23_13_23_096

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_13_23_096

Page: cote 23, scan 96. Written by tools/done.py from out/progress.log, 2026-12-02 09:40:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:22:13 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=16
2026-12-02 09:23:40 UTC  CROP  P02 P02_c01.jpg scan_box=789,99,989,165 size=700x231
2026-12-02 09:23:41 UTC  CROP  P04 P04_c01.jpg scan_box=462,383,1028,513 size=700x161
2026-12-02 09:23:41 UTC  CROP  P06 P06_c01.jpg scan_box=1095,740,1299,835 size=700x326
2026-12-02 09:23:41 UTC  CROP  P07 P07_c01.jpg scan_box=267,861,496,966 size=700x321
2026-12-02 09:23:41 UTC  CROP  P09 P09_c01.jpg scan_box=483,1200,1092,1317 size=700x134
2026-12-02 09:23:41 UTC  CROP  P11 P11_c01.jpg scan_box=456,1474,904,1617 size=700x223
2026-12-02 09:23:41 UTC  CROP  P11 P11_c02.jpg scan_box=904,1469,1359,1597 size=700x197
2026-12-02 09:23:42 UTC  CROP  P12 P12_c01.jpg scan_box=384,1633,1006,1737 size=700x117 on=page.jpg
2026-12-02 09:23:42 UTC  CROP  P13 P13_c01.jpg scan_box=680,1763,1041,1844 size=700x157
2026-12-02 09:23:42 UTC  CROP  P13 P13_c02.jpg scan_box=1055,1750,1488,1843 size=700x150
2026-12-02 09:23:42 UTC  CROP  P15 P15_c01.jpg scan_box=1428,1958,1572,2030 size=700x350
2026-12-02 09:23:42 UTC  CROP  P17 P17_c01.jpg scan_box=3,64,309,419 size=603x700 on=page.jpg
2026-12-02 09:23:42 UTC  CROP  P17 P17_c02.jpg scan_box=3,338,251,735 size=437x700 on=page.jpg
2026-12-02 09:23:43 UTC  CROP  P17 P17_c03.jpg scan_box=11,620,339,944 size=700x691 on=page.jpg
2026-12-02 09:23:43 UTC  CROP  P18 P18_c01.jpg scan_box=49,1176,419,1508 size=700x628 on=page.jpg
2026-12-02 09:23:43 UTC  CROP  P18 P18_c02.jpg scan_box=45,1458,431,1733 size=700x499 on=page.jpg
2026-12-02 09:26:30 UTC  READINGS  places=11 letters=21 seen_sha256=2daea3806c6202095f53bd58d8070c4b831dc1d58abb264ec2dc93670cc0b465
2026-12-02 09:29:06 UTC  APPLY  places=11 changed=3 page_sha256=fdae576301c8b7c32c99ed10c6e57f049700b7ab4bb04a9e28881aea58503e48 answers_sha256=db4a0d4829ef586dd72c51290c3315d368fa0ff6919f78a2ba891f4c32cc0c50 unknown_commands=0
2026-12-02 09:29:06 UTC  DONE  all conditions hold
2026-12-02 09:39:46 UTC  APPLY  places=11 changed=3 page_sha256=fdae576301c8b7c32c99ed10c6e57f049700b7ab4bb04a9e28881aea58503e48 answers_sha256=544f56f73290e0d4d94f42e14b73c9a8ac4464d397f2e5becfe19086cccd9941 unknown_commands=0
2026-12-02 09:39:46 UTC  DONE  all conditions hold
2026-12-02 09:40:11 UTC  DONE  all conditions hold
```
