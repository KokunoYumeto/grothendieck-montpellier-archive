# How the run worked: Q138_04_138_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_04_138_020

Page: cote 138, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 13:15:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:30:30 UTC  PLACES  places=15 pictures=3 his=0 placed_by_map=9
2026-12-02 12:31:47 UTC  CROP  P01 P01_c01.jpg scan_box=110,91,348,460 size=451x700
2026-12-02 12:31:48 UTC  CROP  P02 P02_c01.jpg scan_box=1138,22,1281,466 size=225x700
2026-12-02 12:31:48 UTC  CROP  P02 P02_c02.jpg scan_box=641,353,1076,479 size=700x203
2026-12-02 12:31:48 UTC  CROP  P04 P04_c01.jpg scan_box=236,879,312,952 size=700x672 on=G02
2026-12-02 12:31:48 UTC  CROP  P05 P05_c01.jpg scan_box=164,968,230,1035 size=690x700 on=G02
2026-12-02 12:31:48 UTC  CROP  P06 P06_c01.jpg scan_box=287,1294,373,1382 size=684x700 on=G02
2026-12-02 12:31:48 UTC  CROP  P07 P07_c01.jpg scan_box=155,1091,211,1178 size=451x700 on=G02
2026-12-02 12:31:49 UTC  CROP  P08 P08_c01.jpg scan_box=183,1221,246,1293 size=612x700 on=G02
2026-12-02 12:31:49 UTC  CROP  P09 P09_c01.jpg scan_box=204,1122,257,1190 size=546x700 on=G02
2026-12-02 12:31:49 UTC  CROP  P10 P10_c01.jpg scan_box=244,1115,302,1190 size=541x700 on=G02
2026-12-02 12:31:49 UTC  CROP  P11 P11_c01.jpg scan_box=818,1201,1157,1305 size=700x215
2026-12-02 12:31:49 UTC  CROP  P12 P12_c01.jpg scan_box=151,1467,360,1595 size=700x429 on=page.jpg
2026-12-02 12:31:50 UTC  CROP  P13 P13_c01.jpg scan_box=305,1463,438,1583 size=700x632
2026-12-02 12:31:50 UTC  CROP  P14 P14_c01.jpg scan_box=527,1478,833,1575 size=700x222
2026-12-02 12:31:50 UTC  CROP  P15 P15_c01.jpg scan_box=629,1844,919,1967 size=700x297
2026-12-02 12:31:50 UTC  CROP  P16 P16_c01.jpg scan_box=988,1683,1301,1759 size=700x170
2026-12-02 12:32:35 UTC  CROP  P05 P05_c02.jpg scan_box=152,1092,214,1176 size=517x700 on=G02
2026-12-02 12:32:35 UTC  CROP  P07 P07_c02.jpg scan_box=163,963,228,1030 size=679x700 on=G02
2026-12-02 12:32:35 UTC  CROP  P02 P02_c03.jpg scan_box=1166,27,1458,508 size=425x700 on=page.jpg
2026-12-02 12:32:35 UTC  CROP  P11 P11_c02.jpg scan_box=824,1010,914,1100 size=700x700
2026-12-02 12:33:30 UTC  READINGS  places=15 letters=30 seen_sha256=05a7523a1917e23d6630d6ef2ab3895b78ac22f9c40120d2e33bba75c68da6e5
2026-12-02 12:34:49 UTC  CROP  P12 P12_c02.jpg scan_box=151,1467,603,1611 size=700x223 on=page.jpg
2026-12-02 12:37:18 UTC  APPLY  places=15 changed=4 page_sha256=30c381ea6c9545e77c6ee7f7dd4922a4544b4fd35c9283382bcc07d3a98b136b answers_sha256=1edd491d4f4ecacfb8f0b4d7fa47ffd3d0ba88f40d0518f7831a71d5e0be28cf unknown_commands=0
2026-12-02 12:37:18 UTC  DONE  all conditions hold
2026-12-02 13:09:59 UTC  DONE  all conditions hold
2026-12-02 13:15:29 UTC  DONE  all conditions hold
```
