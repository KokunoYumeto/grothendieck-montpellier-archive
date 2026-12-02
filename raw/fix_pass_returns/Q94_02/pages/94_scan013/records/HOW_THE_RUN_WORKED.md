# How the run worked: Q94_02_94_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q94_02_94_013

Page: cote 94, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 12:58:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:34:34 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=12
2026-12-02 12:36:08 UTC  CROP  P01 P01_c01.jpg scan_box=1050,242,1329,343 size=700x253
2026-12-02 12:36:08 UTC  CROP  P02 P02_c01.jpg scan_box=1348,366,1507,470 size=700x458
2026-12-02 12:36:08 UTC  CROP  P03 P03_c01.jpg scan_box=603,434,1066,535 size=700x153
2026-12-02 12:36:09 UTC  CROP  P03 P03_c02.jpg scan_box=1445,473,1667,611 size=700x435
2026-12-02 12:36:09 UTC  CROP  P04 P04_c01.jpg scan_box=989,568,1139,654 size=700x401
2026-12-02 12:36:09 UTC  CROP  P04 P04_c02.jpg scan_box=1237,533,1637,596 size=700x110
2026-12-02 12:36:10 UTC  CROP  P05 P05_c01.jpg scan_box=1258,580,1479,640 size=700x190
2026-12-02 12:36:10 UTC  CROP  P06 P06_c01.jpg scan_box=728,788,1407,896 size=700x111
2026-12-02 12:36:10 UTC  CROP  P06 P06_c02.jpg scan_box=1200,1250,1663,1389 size=700x210 on=G03
2026-12-02 12:36:10 UTC  CROP  P07 P07_c01.jpg scan_box=464,1498,554,1569 size=700x552
2026-12-02 12:36:11 UTC  CROP  P08 P08_c01.jpg scan_box=538,1490,1052,1592 size=700x139
2026-12-02 12:36:11 UTC  CROP  P08 P08_c02.jpg scan_box=1151,1484,1601,1607 size=700x191
2026-12-02 12:36:11 UTC  CROP  P09 P09_c01.jpg scan_box=384,1657,958,1782 size=700x152
2026-12-02 12:36:11 UTC  CROP  P10 P10_c01.jpg scan_box=480,1849,576,1947 size=686x700
2026-12-02 12:36:11 UTC  CROP  P11 P11_c01.jpg scan_box=601,1865,1234,1974 size=700x121
2026-12-02 12:36:12 UTC  CROP  P12 P12_c01.jpg scan_box=663,1948,908,2056 size=700x309
2026-12-02 12:36:12 UTC  CROP  P13 P13_c01.jpg scan_box=68,1632,322,1865 size=700x642
2026-12-02 12:37:26 UTC  READINGS  places=13 letters=25 seen_sha256=465a6cd86ee569ea17625601ed6090a453b74e32f4f5db9bd3ef5f65682ce008
2026-12-02 12:42:03 UTC  APPLY  places=13 changed=6 page_sha256=06d8642aa7f6aa169a1310c2ed488a80acaed1d23b556667161dd9e73c422d86 answers_sha256=d866e065ebb27c80e1637129231f4d09be84d26eb62dd0e1bec3d4df8f512555 unknown_commands=0
2026-12-02 12:42:03 UTC  DONE  all conditions hold
2026-12-02 12:45:36 UTC  APPLY  places=13 changed=6 page_sha256=06d8642aa7f6aa169a1310c2ed488a80acaed1d23b556667161dd9e73c422d86 answers_sha256=a54158478422f9c0188ed58ffbdfc91b598e6ee2543cf8621872bfbdb6a856ff unknown_commands=0
2026-12-02 12:45:36 UTC  DONE  all conditions hold
2026-12-02 12:58:21 UTC  DONE  all conditions hold
```
