# How the run worked: Q157x5_37_157-5_185

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_37_157-5_185

Page: cote 157-5, scan 185. Written by tools/done.py from out/progress.log, 2026-12-03 20:47:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:40:20 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=14
2026-12-03 20:40:44 UTC  CROP  P01 P01_c01.jpg scan_box=489,150,697,240 size=700x303
2026-12-03 20:40:44 UTC  CROP  P02 P02_c01.jpg scan_box=142,510,487,668 size=700x321
2026-12-03 20:40:44 UTC  CROP  P04 P04_c01.jpg scan_box=837,921,1158,1035 size=700x249
2026-12-03 20:40:44 UTC  CROP  P05 P05_c01.jpg scan_box=171,1045,403,1195 size=700x453
2026-12-03 20:40:44 UTC  CROP  P08 P08_c01.jpg scan_box=258,1460,566,1600 size=700x318
2026-12-03 20:40:44 UTC  CROP  P10 P10_c01.jpg scan_box=1453,1444,1676,1593 size=700x468
2026-12-03 20:40:44 UTC  CROP  P11 P11_c01.jpg scan_box=482,1626,704,1749 size=700x388
2026-12-03 20:40:44 UTC  CROP  P12 P12_c01.jpg scan_box=714,1617,1160,1793 size=700x276
2026-12-03 20:40:45 UTC  CROP  P13 P13_c01.jpg scan_box=244,1971,923,2118 size=700x152
2026-12-03 20:40:45 UTC  CROP  P13 P13_c02.jpg scan_box=901,1911,1621,2079 size=700x163
2026-12-03 20:40:45 UTC  CROP  P15 P15_c01.jpg scan_box=16,327,445,808 size=624x700
2026-12-03 20:40:45 UTC  CROP  P15 P15_c02.jpg scan_box=8,699,268,1243 size=335x700
2026-12-03 20:40:45 UTC  CROP  P13 P13_c03.jpg scan_box=687,1867,1070,1970 size=700x188
2026-12-03 20:40:57 UTC  CROP  P15 P15_c03.jpg scan_box=8,371,453,1048 size=460x700
2026-12-03 20:41:58 UTC  READINGS  places=10 letters=10 seen_sha256=cc04a87f01f62fc3ee72104b22dc8aad76d10c9f73f54fe5599f2a5b33140177
2026-12-03 20:42:43 UTC  APPLY  places=10 changed=7 page_sha256=f73c633b6b31018f4c27821b8c24c530c469e0b0104a2070e6cd0cb71672e538 answers_sha256=59951fda3d5140cbaf47a0dd746834bda7150a1c20e42239b0576a022e906e16 unknown_commands=0
2026-12-03 20:42:43 UTC  DONE  all conditions hold
2026-12-03 20:47:55 UTC  DONE  all conditions hold
```
