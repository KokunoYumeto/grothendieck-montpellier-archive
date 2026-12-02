# How the run worked: Q90_03_90_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q90_03_90_023

Page: cote 90, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 12:57:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:36:10 UTC  PLACES  places=7 pictures=6 his=0 placed_by_map=24
2026-12-02 12:38:11 UTC  CROP  P01 P01_c01.jpg scan_box=810,1922,1051,1991 size=700x200 on=page.jpg
2026-12-02 12:38:11 UTC  CROP  P02 P02_c01.jpg scan_box=312,1918,472,1991 size=700x319 on=page.jpg
2026-12-02 12:38:11 UTC  CROP  P04 P04_c01.jpg scan_box=594,1486,1000,1580 size=700x162 on=G05
2026-12-02 12:38:11 UTC  CROP  P07 P07_c01.jpg scan_box=681,1215,1171,1280 size=700x93 on=G04
2026-12-02 12:38:11 UTC  CROP  P18 P18_c01.jpg scan_box=269,623,521,677 size=700x150 on=G02
2026-12-02 12:38:12 UTC  CROP  P25 P25_c01.jpg scan_box=1309,1271,1641,1918 size=359x700 on=page.jpg
2026-12-02 12:38:12 UTC  CROP  P26 P26_c01.jpg scan_box=1324,312,1565,468 size=700x453 on=page.jpg
2026-12-02 12:39:34 UTC  CROP  P04 P04_c02.jpg scan_box=180,1805,392,1885 size=700x264 on=G06
2026-12-02 12:39:35 UTC  CROP  P25 P25_c02.jpg scan_box=1305,1179,1633,1484 size=700x651 on=page.jpg
2026-12-02 12:41:26 UTC  READINGS  places=7 letters=7 seen_sha256=4523f15ab609bd494cc0169ef05396870e253cef012c9aa060ecdb68e3c65a15
2026-12-02 12:44:12 UTC  CROP  X01 X01_c01.jpg scan_box=458,1326,950,1401 size=700x107 on=G04
2026-12-02 12:44:12 UTC  CROP  X02 X02_c01.jpg scan_box=541,284,929,343 size=700x106 on=G02
2026-12-02 12:44:12 UTC  CROP  X03 X03_c01.jpg scan_box=885,223,1291,285 size=700x107 on=G01
2026-12-02 12:44:13 UTC  CROP  X04 X04_c01.jpg scan_box=870,130,1302,202 size=700x117 on=G01
2026-12-02 12:44:13 UTC  CROP  P23 P23_c01.jpg scan_box=224,444,687,503 size=700x89 on=G02
2026-12-02 12:50:26 UTC  APPLY  places=7 changed=8 page_sha256=b69ece980aa3c35d873c01444de6e2860184abbe902c600e8b249fac4661f11e answers_sha256=95e81e875b0dadeea76144358dc1796331e5275849f3dd91e8a4ff7263a92ea6 unknown_commands=0
2026-12-02 12:50:26 UTC  DONE  all conditions hold
2026-12-02 12:57:55 UTC  DONE  all conditions hold
```
