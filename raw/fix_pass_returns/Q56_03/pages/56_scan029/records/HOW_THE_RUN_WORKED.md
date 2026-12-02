# How the run worked: Q56_03_56_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q56_03_56_029

Page: cote 56, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 19:54:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 7 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |
| kept, on a close-up | 9 |

Changed without a close-up: P03 (none (G02 x1.00)).

## The log

```
2026-12-02 19:26:50 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=26
2026-12-02 19:28:02 UTC  CROP  P01 P01_c01.jpg scan_box=19,2063,176,2148 size=700x379 on=page.jpg
2026-12-02 19:28:02 UTC  CROP  P02 P02_c01.jpg scan_box=161,1880,538,1951 size=700x132 on=G05
2026-12-02 19:28:02 UTC  CROP  P05 P05_c01.jpg scan_box=1215,1490,1289,1524 size=700x322 on=G04
2026-12-02 19:28:03 UTC  CROP  P06 P06_c01.jpg scan_box=22,1453,737,1541 size=700x86 on=page.jpg
2026-12-02 19:28:03 UTC  CROP  P06 P06_c02.jpg scan_box=721,1438,1463,1514 size=700x72 on=page.jpg
2026-12-02 19:28:03 UTC  CROP  P07 P07_c01.jpg scan_box=1213,1416,1284,1468 size=700x513 on=G04
2026-12-02 19:28:03 UTC  CROP  P08 P08_c01.jpg scan_box=549,1413,621,1463 size=700x486 on=G04
2026-12-02 19:28:04 UTC  CROP  P11 P11_c01.jpg scan_box=1096,1181,1196,1234 size=700x371 on=G04
2026-12-02 19:28:04 UTC  CROP  P14 P14_c01.jpg scan_box=1014,871,1315,912 size=700x95 on=G03
2026-12-02 19:28:04 UTC  CROP  P16 P16_c01.jpg scan_box=444,809,984,905 size=700x124 on=G02
2026-12-02 19:28:05 UTC  CROP  P17 P17_c01.jpg scan_box=811,741,1435,794 size=700x59 on=G02
2026-12-02 19:28:05 UTC  CROP  P18 P18_c01.jpg scan_box=1317,663,1435,726 size=700x374 on=G02
2026-12-02 19:28:06 UTC  CROP  P22 P22_c01.jpg scan_box=109,317,174,363 size=700x495 on=G01
2026-12-02 19:28:06 UTC  CROP  P23 P23_c01.jpg scan_box=1097,183,1152,222 size=700x496 on=G01
2026-12-02 19:28:07 UTC  CROP  P24 P24_c01.jpg scan_box=920,100,993,161 size=700x585 on=G01
2026-12-02 19:28:08 UTC  CROP  P25 P25_c01.jpg scan_box=516,77,607,170 size=685x700 on=G01
2026-12-02 19:28:08 UTC  CROP  P26 P26_c01.jpg scan_box=12,100,211,162 size=700x218 on=G01
2026-12-02 19:28:09 UTC  CROP  P27 P27_c01.jpg scan_box=1439,1706,1649,1881 size=700x583 on=G05
2026-12-02 19:29:29 UTC  READINGS  places=17 letters=33 seen_sha256=997d2f473680d5d739580d77d2bfe7d3e93f8324920a11e7a1c8e9b9e97f4706
2026-12-02 19:32:36 UTC  APPLY  places=17 changed=9 page_sha256=d768edea4486dbccc8f4fd3202f3553ec2b7f46bdd9b6db806b8b950d3be92bc answers_sha256=a113a1008edbe749cb06989ebda6eae690db0b3581cbdb4ec07f70530f13c9a2 unknown_commands=1
2026-12-02 19:32:36 UTC  DONE  all conditions hold
2026-12-02 19:42:13 UTC  APPLY  places=17 changed=9 page_sha256=3eb4f75945f472c0d9be99306f8ca09992c4e1bd124c3d4bffd683a4df111eb7 answers_sha256=4d2b568ff9f1751beaad1e2198ac6fac656e0411c82df766d7e69d72d6c1442f unknown_commands=1
2026-12-02 19:42:14 UTC  DONE  all conditions hold
2026-12-02 19:52:48 UTC  APPLY  places=17 changed=9 page_sha256=7d65a2dcdd8c2cfcb354cfb223cb70e786504ddfceae51517cd2761b8115658d answers_sha256=555537df55284b5fc153b72ed5e1ead0351d5c47f3555c2f95941362e5cfcc5e unknown_commands=0
2026-12-02 19:52:48 UTC  DONE  all conditions hold
2026-12-02 19:54:30 UTC  DONE  all conditions hold
```
