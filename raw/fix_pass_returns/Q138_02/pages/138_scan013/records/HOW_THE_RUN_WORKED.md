# How the run worked: Q138_02_138_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_02_138_013

Page: cote 138, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 13:29:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 6 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:13:27 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=11
2026-12-02 13:15:20 UTC  CROP  P01 P01_c01.jpg scan_box=591,154,687,267 size=595x700
2026-12-02 13:15:21 UTC  CROP  P01 P01_c02.jpg scan_box=680,184,933,304 size=700x332
2026-12-02 13:15:21 UTC  CROP  P02 P02_c01.jpg scan_box=541,478,708,592 size=700x478
2026-12-02 13:15:21 UTC  CROP  P03 P03_c01.jpg scan_box=1187,533,1600,681 size=700x251
2026-12-02 13:15:21 UTC  CROP  P04 P04_c01.jpg scan_box=1097,966,1204,1200 size=320x700
2026-12-02 13:15:21 UTC  CROP  P06 P06_c01.jpg scan_box=493,1259,707,1342 size=700x271
2026-12-02 13:15:22 UTC  CROP  P06 P06_c02.jpg scan_box=704,1255,1224,1351 size=700x129
2026-12-02 13:15:22 UTC  CROP  P07 P07_c01.jpg scan_box=702,1614,953,1700 size=700x240
2026-12-02 13:15:22 UTC  CROP  P07 P07_c02.jpg scan_box=768,1691,1041,1809 size=700x303
2026-12-02 13:15:22 UTC  CROP  P09 P09_c01.jpg scan_box=974,2142,1207,2238 size=700x288
2026-12-02 13:15:22 UTC  CROP  P11 P11_c01.jpg scan_box=1312,2250,1613,2357 size=700x249
2026-12-02 13:16:30 UTC  READINGS  places=8 letters=14 seen_sha256=7d257a8838cfdae24e4fe8ef329095c0217d166bc9508c4b0d2041a3154c109d
2026-12-02 13:18:14 UTC  CROP  X01 X01_c01.jpg scan_box=264,1432,700,1596 size=700x263 on=page.jpg
2026-12-02 13:21:04 UTC  APPLY  places=8 changed=6 page_sha256=0eb3ee84c198a5c416f7cb724ff9fea9f295f6bfaa2c5399e8a850d7c95fa0e0 answers_sha256=0360a5f2d95dfb1ee219f4edf8705a0b9de9240ce5533514c9dc5b990ec6e653 unknown_commands=0
2026-12-02 13:21:04 UTC  DONE  all conditions hold
2026-12-02 13:27:36 UTC  DONE  all conditions hold
2026-12-02 13:29:00 UTC  DONE  all conditions hold
```
