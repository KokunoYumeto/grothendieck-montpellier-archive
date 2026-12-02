# How the run worked: Q75sm_07_75_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q75sm_07_75_020

Page: cote 75, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 15:51:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:48:12 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=22
2026-12-02 15:48:59 UTC  CROP  P01 P01_c01.jpg scan_box=527,280,777,355 size=700x210
2026-12-02 15:48:59 UTC  CROP  P02 P02_c01.jpg scan_box=1360,357,1585,440 size=700x258
2026-12-02 15:48:59 UTC  CROP  P06 P06_c01.jpg scan_box=802,838,969,915 size=700x323
2026-12-02 15:49:00 UTC  CROP  P07 P07_c01.jpg scan_box=598,963,711,1046 size=700x514
2026-12-02 15:49:00 UTC  CROP  P12 P12_c01.jpg scan_box=926,1213,1133,1334 size=700x409
2026-12-02 15:49:00 UTC  CROP  P13 P13_c01.jpg scan_box=286,1372,590,1519 size=700x338
2026-12-02 15:49:00 UTC  CROP  P13 P13_c02.jpg scan_box=590,1400,746,1503 size=700x462
2026-12-02 15:49:00 UTC  CROP  P15 P15_c01.jpg scan_box=1160,1534,1302,1617 size=700x409
2026-12-02 15:49:00 UTC  CROP  P16 P16_c01.jpg scan_box=445,1701,899,1850 size=700x230
2026-12-02 15:49:01 UTC  CROP  P16 P16_c02.jpg scan_box=872,1695,1549,1847 size=700x157
2026-12-02 15:49:01 UTC  CROP  P19 P19_c01.jpg scan_box=679,2003,752,2080 size=664x700
2026-12-02 15:49:01 UTC  CROP  P21 P21_c01.jpg scan_box=491,2130,857,2249 size=700x228
2026-12-02 15:49:01 UTC  CROP  X01 X01_c01.jpg scan_box=363,1295,587,1363 size=700x212 on=G02
2026-12-02 15:50:07 UTC  READINGS  places=11 letters=11 seen_sha256=c515b00f76d360d5e5e7b5c1bc213f865ae92c663d627bd34ba43ba95322a852
2026-12-02 15:51:49 UTC  APPLY  places=11 changed=6 page_sha256=21ffd7737fa28276036c88704a08f5d392ace626487a3a6be67f51daa49fbeb3 answers_sha256=ea48ae1feec5a04ec23487389ae082e0ea5ab437f441ec2780dd00e480cc48c4 unknown_commands=0
2026-12-02 15:51:49 UTC  DONE  all conditions hold
```
