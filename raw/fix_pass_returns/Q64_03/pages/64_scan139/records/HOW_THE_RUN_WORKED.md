# How the run worked: Q64_03_64_139

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_03_64_139

Page: cote 64, scan 139. Written by tools/done.py from out/progress.log, 2026-12-02 13:06:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:39:55 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=20
2026-12-02 12:42:41 UTC  CROP  P01 P01_c01.jpg scan_box=300,38,590,124 size=700x208
2026-12-02 12:42:41 UTC  CROP  P01 P01_c02.jpg scan_box=562,35,930,119 size=700x160
2026-12-02 12:42:42 UTC  CROP  P03 P03_c01.jpg scan_box=604,135,658,208 size=518x700
2026-12-02 12:42:42 UTC  CROP  P04 P04_c01.jpg scan_box=1004,122,1148,196 size=700x360
2026-12-02 12:42:42 UTC  CROP  P06 P06_c01.jpg scan_box=633,214,846,312 size=700x322
2026-12-02 12:42:42 UTC  CROP  P06 P06_c02.jpg scan_box=943,207,1285,305 size=700x201
2026-12-02 12:42:42 UTC  CROP  P07 P07_c01.jpg scan_box=952,316,1152,419 size=700x360
2026-12-02 12:42:43 UTC  CROP  P09 P09_c01.jpg scan_box=778,652,1052,749 size=700x248
2026-12-02 12:42:43 UTC  CROP  P10 P10_c01.jpg scan_box=346,752,718,865 size=700x213
2026-12-02 12:42:43 UTC  CROP  P12 P12_c01.jpg scan_box=228,1102,642,1313 size=700x357
2026-12-02 12:42:43 UTC  CROP  P18 P18_c01.jpg scan_box=1323,1899,1532,1980 size=700x271
2026-12-02 12:42:43 UTC  CROP  P19 P19_c01.jpg scan_box=1511,2091,1657,2184 size=700x446
2026-12-02 12:42:44 UTC  CROP  P21 P21_c01.jpg scan_box=23,215,680,695 size=700x511 on=page.jpg
2026-12-02 12:42:44 UTC  CROP  P21 P21_c02.jpg scan_box=435,283,1003,723 size=700x542 on=page.jpg
2026-12-02 12:42:44 UTC  CROP  P21 P21_c03.jpg scan_box=23,723,640,1203 size=700x545 on=page.jpg
2026-12-02 12:42:44 UTC  CROP  P21 P21_c04.jpg scan_box=23,1175,508,1771 size=570x700 on=page.jpg
2026-12-02 12:42:44 UTC  CROP  X01 X01_c01.jpg scan_box=1040,1376,1227,1475 size=700x371 on=G03
2026-12-02 12:43:26 UTC  CROP  P20 P20_c01.jpg scan_box=670,2249,846,2327 size=700x310
2026-12-02 12:45:14 UTC  READINGS  places=14 letters=28 seen_sha256=7270845c849c7d378a1979d60160e079952c1346fa3e22b95a9e40243443be07
2026-12-02 12:49:10 UTC  APPLY  places=14 changed=5 page_sha256=21d05f92b3015577aeab062221d1fa94246e412534044ce9e588468830ad4c07 answers_sha256=827901c33c435e8f8ce836bb67e6fe0ff7aa118e09dd962a05b1b9e91790d467 unknown_commands=0
2026-12-02 12:49:11 UTC  DONE  all conditions hold
2026-12-02 13:02:02 UTC  APPLY  places=14 changed=5 page_sha256=21d05f92b3015577aeab062221d1fa94246e412534044ce9e588468830ad4c07 answers_sha256=5c0e37028628e7786a7019a7ac3e9a20975bc339babc05ad9993eed96e0687bc unknown_commands=0
2026-12-02 13:02:02 UTC  DONE  all conditions hold
2026-12-02 13:06:23 UTC  DONE  all conditions hold
```
