# How the run worked: Q29_04_29_188

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_04_29_188

Page: cote 29, scan 188. Written by tools/done.py from out/progress.log, 2026-12-03 12:29:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:21:33 UTC  PLACES  places=9 pictures=3 his=1 placed_by_map=8
2026-12-03 12:22:47 UTC  CROP  P01 P01_c01.jpg scan_box=685,42,930,108 size=700x189
2026-12-03 12:22:47 UTC  CROP  P02 P02_c01.jpg scan_box=1123,42,1208,105 size=700x519
2026-12-03 12:22:47 UTC  CROP  P03 P03_c01.jpg scan_box=353,266,540,361 size=700x356
2026-12-03 12:22:48 UTC  CROP  P03 P03_c02.jpg scan_box=992,555,1246,628 size=700x201
2026-12-03 12:22:48 UTC  CROP  P04 P04_c01.jpg scan_box=1057,649,1179,770 size=700x694
2026-12-03 12:22:48 UTC  CROP  P04 P04_c02.jpg scan_box=1143,747,1282,883 size=700x685
2026-12-03 12:22:48 UTC  CROP  P05 P05_c01.jpg scan_box=313,938,639,1028 size=700x193
2026-12-03 12:22:48 UTC  CROP  P05 P05_c02.jpg scan_box=768,1009,954,1114 size=700x395
2026-12-03 12:22:49 UTC  CROP  P06 P06_c01.jpg scan_box=1006,1139,1302,1238 size=700x234
2026-12-03 12:22:49 UTC  CROP  P07 P07_c01.jpg scan_box=910,1211,1166,1314 size=700x282 on=G03
2026-12-03 12:22:49 UTC  CROP  P08 P08_c01.jpg scan_box=501,1379,643,1468 size=700x439
2026-12-03 12:22:49 UTC  CROP  P09 P09_c01.jpg scan_box=57,1194,313,1317 size=700x336 on=G03
2026-12-03 12:23:29 UTC  CROP  P09 P09_c02.jpg scan_box=19,2049,122,2149 size=700x680 on=page.jpg
2026-12-03 12:24:12 UTC  READINGS  places=9 letters=18 seen_sha256=0e9e028664e952c8b7290a92536e9c8029d5b85d3bc39d4dc33099a3a528f164
2026-12-03 12:26:59 UTC  APPLY  places=9 changed=3 page_sha256=e36ad5ef18af0c09dad65df7b404ef8e34bf4c13dc1cfeea1703f0bf0d6cf3ff answers_sha256=68aae106cfe40ae7f17cfe7a35d1a061203178eeca97252a4c9d9c51a5a91dc2 unknown_commands=1
2026-12-03 12:26:59 UTC  DONE  all conditions hold
2026-12-03 12:29:16 UTC  DONE  all conditions hold
```
