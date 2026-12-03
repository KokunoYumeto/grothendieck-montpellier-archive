# How the run worked: Q157x3_27_157-3_133

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_27_157-3_133

Page: cote 157-3, scan 133. Written by tools/done.py from out/progress.log, 2026-12-03 18:16:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:12:22 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=23
2026-12-03 18:13:05 UTC  CROP  P03 P03_c01.jpg scan_box=308,405,572,496 size=700x241
2026-12-03 18:13:06 UTC  CROP  P04 P04_c01.jpg scan_box=811,405,948,478 size=700x373
2026-12-03 18:13:06 UTC  CROP  P06 P06_c01.jpg scan_box=974,519,1319,613 size=700x191
2026-12-03 18:13:06 UTC  CROP  P08 P08_c01.jpg scan_box=886,619,1020,703 size=700x439
2026-12-03 18:13:06 UTC  CROP  P13 P13_c01.jpg scan_box=510,1039,717,1139 size=700x338
2026-12-03 18:13:06 UTC  CROP  P13 P13_c02.jpg scan_box=664,1123,851,1239 size=700x434
2026-12-03 18:13:06 UTC  CROP  P15 P15_c01.jpg scan_box=918,1425,1042,1525 size=700x565
2026-12-03 18:13:07 UTC  CROP  P17 P17_c01.jpg scan_box=381,1822,604,1917 size=700x298
2026-12-03 18:13:07 UTC  CROP  P19 P19_c01.jpg scan_box=900,1802,1034,1873 size=700x371
2026-12-03 18:13:07 UTC  CROP  P23 P23_c01.jpg scan_box=1133,2193,1379,2268 size=700x213
2026-12-03 18:13:07 UTC  CROP  P23 P23_c02.jpg scan_box=1407,2170,1561,2268 size=700x445
2026-12-03 18:13:59 UTC  READINGS  places=9 letters=9 seen_sha256=83b3785f85064e0ab5097353a3a9cc491557aaf65bcae531176dd35f8354dc6f
2026-12-03 18:14:18 UTC  CROP  P13 P13_c03.jpg scan_box=510,1209,722,1291 size=700x271
2026-12-03 18:16:13 UTC  APPLY  places=9 changed=6 page_sha256=7670783db3689cbea40b8f80192d892bb37617128b46b2ed5923d63a32b86415 answers_sha256=f4ce0460c094bff7c77c580273ca9922a8a96f5f61d0fb3ac721baa1d1d1b06b unknown_commands=0
2026-12-03 18:16:13 UTC  DONE  all conditions hold
```
