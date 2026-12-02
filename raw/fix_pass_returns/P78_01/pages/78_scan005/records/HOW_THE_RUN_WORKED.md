# How the run worked: P78_01_78_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_01_78_005

Page: cote 78, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 08:30:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:43:35 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=25
2026-12-02 08:15:15 UTC  CROP  P04 P04_c01.jpg scan_box=1473,405,1572,497 size=700x651
2026-12-02 08:15:15 UTC  CROP  P05 P05_c01.jpg scan_box=566,499,683,575 size=700x455
2026-12-02 08:15:16 UTC  CROP  P06 P06_c01.jpg scan_box=372,558,507,653 size=700x493
2026-12-02 08:15:16 UTC  CROP  P07 P07_c01.jpg scan_box=538,837,675,921 size=700x429
2026-12-02 08:15:17 UTC  CROP  P08 P08_c01.jpg scan_box=1147,905,1312,1004 size=700x420
2026-12-02 08:15:17 UTC  CROP  P09 P09_c01.jpg scan_box=803,997,1162,1106 size=700x213
2026-12-02 08:15:17 UTC  CROP  P10 P10_c01.jpg scan_box=675,1148,770,1220 size=700x531
2026-12-02 08:15:18 UTC  CROP  P11 P11_c01.jpg scan_box=808,1139,969,1249 size=700x478
2026-12-02 08:15:18 UTC  CROP  P13 P13_c01.jpg scan_box=1441,1242,1638,1335 size=700x330
2026-12-02 08:15:19 UTC  CROP  P14 P14_c01.jpg scan_box=460,1381,570,1435 size=700x344 on=G04
2026-12-02 08:15:19 UTC  CROP  P15 P15_c01.jpg scan_box=801,1328,1089,1438 size=700x267
2026-12-02 08:15:19 UTC  CROP  P16 P16_c01.jpg scan_box=1286,1360,1438,1459 size=700x456
2026-12-02 08:16:20 UTC  CROP  P18 P18_c01.jpg scan_box=476,1562,571,1646 size=700x619
2026-12-02 08:16:21 UTC  CROP  P23 P23_c01.jpg scan_box=1062,1868,1168,1962 size=700x621
2026-12-02 08:16:21 UTC  CROP  P24 P24_c01.jpg scan_box=1400,1976,1510,2056 size=700x509
2026-12-02 08:16:22 UTC  CROP  P25 P25_c01.jpg scan_box=843,2173,972,2277 size=700x564
2026-12-02 08:16:22 UTC  CROP  P26 P26_c01.jpg scan_box=15,1856,471,2351 size=645x700
2026-12-02 08:16:22 UTC  CROP  P27 P27_c01.jpg scan_box=19,1892,459,2139 size=700x393 on=page.jpg
2026-12-02 08:16:23 UTC  CROP  P27 P27_c02.jpg scan_box=15,2083,431,2331 size=700x417 on=page.jpg
2026-12-02 08:16:23 UTC  CROP  P17 P17_c01.jpg scan_box=1043,1446,1317,1558 size=700x286
2026-12-02 08:18:40 UTC  READINGS  places=18 letters=36 seen_sha256=48471c0e43b6a8694322ff6de99daf990c8e3b41f8ebe717fbafbe7b76145510
2026-12-02 08:30:28 UTC  APPLY  places=18 changed=6 page_sha256=556da8ddbe1aa00c20ddf39b1fed313ca11c53350b4e95cb9a4784a846b24482 answers_sha256=d578a2a609a36ce87681602f3963a4dbb2ec2804a1dc0e8eb8bf11287a05ee1b unknown_commands=0
2026-12-02 08:30:28 UTC  DONE  all conditions hold
```
