# How the run worked: Q156x7_14_156-7_077

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_14_156-7_077

Page: cote 156-7, scan 77. Written by tools/done.py from out/progress.log, 2026-12-03 15:04:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:59:53 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=18
2026-12-03 15:00:49 UTC  CROP  P01 P01_c01.jpg scan_box=512,126,597,188 size=700x511
2026-12-03 15:00:49 UTC  CROP  P02 P02_c01.jpg scan_box=628,141,741,200 size=700x365
2026-12-03 15:00:50 UTC  CROP  P03 P03_c01.jpg scan_box=1045,131,1238,198 size=700x243
2026-12-03 15:00:50 UTC  CROP  P04 P04_c01.jpg scan_box=412,433,512,542 size=642x700
2026-12-03 15:00:50 UTC  CROP  P07 P07_c01.jpg scan_box=336,543,445,622 size=700x507
2026-12-03 15:00:50 UTC  CROP  P08 P08_c01.jpg scan_box=625,730,697,796 size=700x642
2026-12-03 15:00:51 UTC  CROP  P09 P09_c01.jpg scan_box=923,632,1115,721 size=700x324
2026-12-03 15:00:51 UTC  CROP  P10 P10_c01.jpg scan_box=488,756,908,853 size=700x162
2026-12-03 15:00:51 UTC  CROP  P11 P11_c01.jpg scan_box=551,1199,728,1312 size=700x447
2026-12-03 15:00:51 UTC  CROP  P11 P11_c02.jpg scan_box=887,1183,1130,1315 size=700x380
2026-12-03 15:00:52 UTC  CROP  P13 P13_c01.jpg scan_box=666,1580,779,1665 size=700x527
2026-12-03 15:00:52 UTC  CROP  P18 P18_c01.jpg scan_box=480,1844,703,1966 size=700x383
2026-12-03 15:00:52 UTC  CROP  P18 P18_c02.jpg scan_box=814,1949,1038,2059 size=700x344
2026-12-03 15:00:52 UTC  CROP  P19 P19_c01.jpg scan_box=480,2216,760,2326 size=700x275
2026-12-03 15:00:53 UTC  CROP  P19 P19_c02.jpg scan_box=859,2172,1130,2315 size=700x369 on=page.jpg
2026-12-03 15:01:35 UTC  CROP  P18 P18_c03.jpg scan_box=1300,1900,1442,1990 size=700x444
2026-12-03 15:02:29 UTC  READINGS  places=12 letters=22 seen_sha256=56bce9731959c299be179ce6bcf37a36a956cfdcf08be767594690c7afe52b33
2026-12-03 15:04:23 UTC  APPLY  places=12 changed=7 page_sha256=82b3e27ea8926e9a85de000b5748c5cea35cb931cd2add33a347b9b3ea6ccf4b answers_sha256=2e7145c5c36c354e36295731fc737ee71d09f2c00d48515392c7ee4c8042d920 unknown_commands=0
2026-12-03 15:04:23 UTC  DONE  all conditions hold
```
