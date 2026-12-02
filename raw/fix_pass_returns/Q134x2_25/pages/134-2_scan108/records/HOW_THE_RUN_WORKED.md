# How the run worked: Q134x2_25_134-2_108

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_25_134-2_108

Page: cote 134-2, scan 108. Written by tools/done.py from out/progress.log, 2026-12-02 13:27:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:05:58 UTC  PLACES  places=10 pictures=10 his=0 placed_by_map=43
2026-12-02 13:06:48 UTC  CROP  P05 P05_c01.jpg scan_box=1153,273,1222,328 size=700x558
2026-12-02 13:06:49 UTC  CROP  P06 P06_c01.jpg scan_box=1279,272,1340,328 size=700x643
2026-12-02 13:06:49 UTC  CROP  P12 P12_c01.jpg scan_box=603,641,666,694 size=700x589
2026-12-02 13:06:49 UTC  CROP  P13 P13_c01.jpg scan_box=523,825,682,877 size=700x229
2026-12-02 13:06:49 UTC  CROP  P20 P20_c01.jpg scan_box=1222,983,1443,1039 size=700x177
2026-12-02 13:06:50 UTC  CROP  P24 P24_c01.jpg scan_box=571,1298,634,1351 size=700x589
2026-12-02 13:06:50 UTC  CROP  P32 P32_c01.jpg scan_box=1458,1568,1543,1625 size=700x469
2026-12-02 13:06:50 UTC  CROP  P37 P37_c01.jpg scan_box=1602,1730,1640,1780 size=532x700
2026-12-02 13:06:51 UTC  CROP  P43 P43_c01.jpg scan_box=1442,2102,1617,2153 size=700x204
2026-12-02 13:06:51 UTC  CROP  P44 P44_c01.jpg scan_box=3,251,359,746 size=503x700 on=page.jpg
2026-12-02 13:07:25 UTC  CROP  P24 P24_c02.jpg scan_box=895,162,945,221 size=593x700 on=G01
2026-12-02 13:07:25 UTC  CROP  P44 P44_c02.jpg scan_box=3,442,239,634 size=700x569 on=page.jpg
2026-12-02 13:08:09 UTC  READINGS  places=10 letters=10 seen_sha256=2a683b9ffd54a7ee5d90d9c48e7d63df285939a423a00a904082d779a79fb4a1
2026-12-02 13:09:57 UTC  CROP  X01 X01_c01.jpg scan_box=1066,929,1303,986 size=700x168 on=G04
2026-12-02 13:11:24 UTC  APPLY  places=10 changed=7 page_sha256=2fc5dcef6f5240f64c82e87f11617ef4f8c69238c4a272bd527d9b86ca629251 answers_sha256=551bca3ae77e5967d7bda836e327468fb25f577ca8b14345cc56c87ecabf0879 unknown_commands=0
2026-12-02 13:11:24 UTC  DONE  all conditions hold
2026-12-02 13:27:36 UTC  DONE  all conditions hold
```
