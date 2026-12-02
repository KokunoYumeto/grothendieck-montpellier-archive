# How the run worked: Q16s_02_16_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q16s_02_16_034

Page: cote 16, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 16:00:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:55:47 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=14
2026-12-02 15:57:01 UTC  CROP  P01 P01_c01.jpg scan_box=525,273,588,360 size=507x700
2026-12-02 15:57:01 UTC  CROP  P02 P02_c01.jpg scan_box=1199,83,1422,151 size=700x213
2026-12-02 15:57:01 UTC  CROP  P02 P02_c02.jpg scan_box=1137,173,1509,299 size=700x237
2026-12-02 15:57:02 UTC  CROP  P04 P04_c01.jpg scan_box=1461,737,1658,875 size=700x490
2026-12-02 15:57:02 UTC  CROP  P04 P04_c02.jpg scan_box=798,917,1048,1013 size=700x269
2026-12-02 15:57:02 UTC  CROP  P06 P06_c01.jpg scan_box=643,1296,894,1378 size=700x229
2026-12-02 15:57:02 UTC  CROP  P07 P07_c01.jpg scan_box=191,1541,525,1639 size=700x205
2026-12-02 15:57:02 UTC  CROP  P09 P09_c01.jpg scan_box=1246,1583,1649,1671 size=700x153
2026-12-02 15:57:02 UTC  CROP  P12 P12_c01.jpg scan_box=1028,1739,1280,1851 size=700x311
2026-12-02 15:57:03 UTC  CROP  P13 P13_c01.jpg scan_box=217,1892,678,1970 size=700x118
2026-12-02 15:57:03 UTC  CROP  X01 X01_c01.jpg scan_box=1052,2043,1439,2110 size=700x121 on=G06
2026-12-02 15:58:07 UTC  READINGS  places=9 letters=11 seen_sha256=6ca64f2f0724b2e91988d9240e51cd281bdc816b590124b804ebe2475707eec3
2026-12-02 16:00:25 UTC  APPLY  places=9 changed=3 page_sha256=713eea275774758275a2d0d5ceab1c7262c87d6bdd9d57a492e7161534b0d482 answers_sha256=50eb0b68d9f7de97ec653ccb8408daff7fd25a6326ff63de77d31065d526adef unknown_commands=0
2026-12-02 16:00:25 UTC  DONE  all conditions hold
```
