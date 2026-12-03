# How the run worked: Q157x5_53_157-5_265

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_53_157-5_265

Page: cote 157-5, scan 265. Written by tools/done.py from out/progress.log, 2026-12-03 17:04:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:57:46 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=18
2026-12-03 16:58:42 UTC  CROP  P01 P01_c01.jpg scan_box=201,175,316,247 size=700x438
2026-12-03 16:58:42 UTC  CROP  P02 P02_c01.jpg scan_box=440,171,711,265 size=700x243
2026-12-03 16:58:42 UTC  CROP  P03 P03_c01.jpg scan_box=725,302,1010,390 size=700x216
2026-12-03 16:58:42 UTC  CROP  P05 P05_c01.jpg scan_box=654,904,954,1005 size=700x236
2026-12-03 16:58:43 UTC  CROP  P06 P06_c01.jpg scan_box=512,1079,627,1152 size=700x444
2026-12-03 16:58:43 UTC  CROP  P08 P08_c01.jpg scan_box=485,1124,738,1189 size=700x180
2026-12-03 16:58:43 UTC  CROP  P08 P08_c02.jpg scan_box=867,1099,1083,1163 size=700x207
2026-12-03 16:58:43 UTC  CROP  P09 P09_c01.jpg scan_box=685,1161,847,1228 size=700x290
2026-12-03 16:58:44 UTC  CROP  P10 P10_c01.jpg scan_box=1293,1102,1472,1203 size=700x395
2026-12-03 16:58:44 UTC  CROP  P11 P11_c01.jpg scan_box=388,1482,601,1562 size=700x263
2026-12-03 16:58:44 UTC  CROP  P16 P16_c01.jpg scan_box=1399,1919,1585,1992 size=700x275
2026-12-03 17:00:06 UTC  READINGS  places=10 letters=10 seen_sha256=a6c7b3ba2faad89a9574323b97746770b8347db506f4458b7bc16895f6bf9d65
2026-12-03 17:02:16 UTC  CROP  P05 P05_c02.jpg scan_box=916,858,1368,945 size=700x135
2026-12-03 17:02:43 UTC  CROP  X01 X01_c01.jpg scan_box=836,2263,966,2323 size=700x323 on=G05
2026-12-03 17:02:43 UTC  CROP  X02 X02_c01.jpg scan_box=341,1073,559,1151 size=700x250 on=G02
2026-12-03 17:04:15 UTC  APPLY  places=10 changed=8 page_sha256=d7d545c0ae861528ef242ee44e8c9791611aa1f8364d21b76b47366fc58d3d15 answers_sha256=a315db95e93b0a266e0be8baa78f4225cea491b90282813e1a87e01dc9c8f948 unknown_commands=0
2026-12-03 17:04:16 UTC  DONE  all conditions hold
```
