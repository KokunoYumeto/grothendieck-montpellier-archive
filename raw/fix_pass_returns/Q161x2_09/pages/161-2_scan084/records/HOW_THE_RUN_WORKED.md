# How the run worked: Q161x2_09_161-2_084

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_09_161-2_084

Page: cote 161-2, scan 84. Written by tools/done.py from out/progress.log, 2026-12-02 09:05:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:40:51 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=29
2026-12-02 08:41:58 UTC  CROP  P01 P01_c01.jpg scan_box=162,154,295,233 size=700x416
2026-12-02 08:41:58 UTC  CROP  P03 P03_c01.jpg scan_box=418,179,488,232 size=700x530
2026-12-02 08:41:58 UTC  CROP  P05 P05_c01.jpg scan_box=1068,228,1219,294 size=700x306
2026-12-02 08:41:58 UTC  CROP  P07 P07_c01.jpg scan_box=1038,371,1169,454 size=700x444
2026-12-02 08:41:59 UTC  CROP  P08 P08_c01.jpg scan_box=172,518,325,575 size=700x261
2026-12-02 08:41:59 UTC  CROP  P10 P10_c01.jpg scan_box=1062,520,1153,568 size=700x369
2026-12-02 08:41:59 UTC  CROP  P11 P11_c01.jpg scan_box=1252,507,1415,575 size=700x292
2026-12-02 08:41:59 UTC  CROP  P13 P13_c01.jpg scan_box=980,585,1169,661 size=700x281
2026-12-02 08:41:59 UTC  CROP  P15 P15_c01.jpg scan_box=283,913,549,978 size=700x171
2026-12-02 08:41:59 UTC  CROP  P17 P17_c01.jpg scan_box=152,1249,331,1331 size=700x321
2026-12-02 08:42:00 UTC  CROP  P18 P18_c01.jpg scan_box=331,1251,569,1334 size=700x244
2026-12-02 08:42:00 UTC  CROP  P20 P20_c01.jpg scan_box=681,1459,896,1528 size=700x225
2026-12-02 08:42:00 UTC  CROP  P21 P21_c01.jpg scan_box=778,1598,1003,1665 size=700x208
2026-12-02 08:42:00 UTC  CROP  P22 P22_c01.jpg scan_box=590,1733,840,1852 size=700x333
2026-12-02 08:42:00 UTC  CROP  P22 P22_c02.jpg scan_box=1326,1713,1697,1821 size=700x204
2026-12-02 08:42:01 UTC  CROP  P23 P23_c01.jpg scan_box=174,1865,273,1947 size=700x580 on=G05
2026-12-02 08:42:01 UTC  CROP  P25 P25_c01.jpg scan_box=509,2010,665,2094 size=700x377
2026-12-02 08:42:01 UTC  CROP  P26 P26_c01.jpg scan_box=790,2015,876,2082 size=700x545
2026-12-02 08:42:01 UTC  CROP  P28 P28_c01.jpg scan_box=650,2087,812,2152 size=700x281
2026-12-02 08:43:05 UTC  READINGS  places=19 letters=38 seen_sha256=289d830ef82f17f86e189b0d6628e75016092db051df0bd90cbdd179103ed878
2026-12-02 08:44:03 UTC  CROP  P02 P02_c01.jpg scan_box=307,184,404,229 size=700x325
2026-12-02 08:44:03 UTC  CROP  P26 P26_c02.jpg scan_box=889,2021,1045,2079 size=700x260
2026-12-02 08:44:03 UTC  CROP  P29 P29_c01.jpg scan_box=605,2154,809,2214 size=700x206
2026-12-02 08:45:39 UTC  APPLY  places=19 changed=3 page_sha256=0587aa1e11b42a17fde08044c64128c56c988328afdc4933c732b9b61ff4daf3 answers_sha256=29302a598c7f78b588dc30367b949f380da29611c7036ca5fcb26303b1c8a5a1 unknown_commands=0
2026-12-02 08:45:39 UTC  DONE  all conditions hold
2026-12-02 09:05:13 UTC  APPLY  places=19 changed=3 page_sha256=0587aa1e11b42a17fde08044c64128c56c988328afdc4933c732b9b61ff4daf3 answers_sha256=9c7d981bb924da9bc938c31b00da12e3c80ac731e8bac1640725b1a067db3fc4 unknown_commands=0
2026-12-02 09:05:13 UTC  DONE  all conditions hold
2026-12-02 09:05:17 UTC  DONE  all conditions hold
```
