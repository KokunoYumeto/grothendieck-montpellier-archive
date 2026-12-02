# How the run worked: Q158_10_158_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_10_158_054

Page: cote 158, scan 54. Written by tools/done.py from out/progress.log, 2026-12-02 13:04:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 12 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:25:24 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=12
2026-12-02 12:26:22 UTC  CROP  P01 P01_c01.jpg scan_box=782,75,894,165 size=700x562
2026-12-02 12:26:23 UTC  CROP  P02 P02_c01.jpg scan_box=1026,2150,1612,2224 size=700x88 on=G03
2026-12-02 12:26:23 UTC  CROP  P03 P03_c01.jpg scan_box=1100,2103,1529,2157 size=700x88 on=G03
2026-12-02 12:26:23 UTC  CROP  P04 P04_c01.jpg scan_box=1134,1991,1507,2049 size=700x109
2026-12-02 12:26:23 UTC  CROP  P05 P05_c01.jpg scan_box=1215,1956,1422,2002 size=700x156
2026-12-02 12:26:24 UTC  CROP  P06 P06_c01.jpg scan_box=1149,1846,1475,1897 size=700x110
2026-12-02 12:26:24 UTC  CROP  P07 P07_c01.jpg scan_box=1129,1768,1603,1828 size=700x89
2026-12-02 12:26:24 UTC  CROP  P08 P08_c01.jpg scan_box=663,2157,863,2210 size=700x186 on=G03
2026-12-02 12:26:24 UTC  CROP  P09 P09_c01.jpg scan_box=334,2000,765,2049 size=700x80 on=G02
2026-12-02 12:26:25 UTC  CROP  P10 P10_c01.jpg scan_box=231,1967,872,2015 size=700x52 on=G02
2026-12-02 12:26:25 UTC  CROP  P11 P11_c01.jpg scan_box=226,1931,869,1975 size=700x48 on=G02
2026-12-02 12:26:25 UTC  CROP  P12 P12_c01.jpg scan_box=770,1768,858,1828 size=700x477 on=G02
2026-12-02 12:27:16 UTC  READINGS  places=12 letters=24 seen_sha256=7bb9070a844c43d57a3cffc469dbce1254e589e3e5c97d5420a03de1612f1976
2026-12-02 12:27:55 UTC  CROP  P01 P01_c02.jpg scan_box=897,76,1017,161 size=700x496
2026-12-02 12:27:55 UTC  CROP  P01 P01_c03.jpg scan_box=982,153,1596,308 size=700x177
2026-12-02 12:28:58 UTC  APPLY  places=12 changed=0 page_sha256=f555c62a38179c76bc6df4795c713ab3261c59c4875432efd3c3a91b35c53be0 answers_sha256=bc793ff51ed11533e2210b794514f536a901ee58663faf7d520cb86e0a3918aa unknown_commands=0
2026-12-02 12:28:58 UTC  DONE  all conditions hold
2026-12-02 13:04:04 UTC  DONE  all conditions hold
```
