# How the run worked: N34_10_34_125

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_10_34_125

Page: cote 34, scan 125. Written by tools/done.py from out/progress.log, 2026-12-01 18:05:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:41:21 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=6
2026-12-01 17:42:15 UTC  CROP  P04 P04_c01.jpg scan_box=1080,228,1280,342 size=700x399
2026-12-01 17:42:16 UTC  CROP  P13 P13_c01.jpg scan_box=871,765,996,843 size=700x437
2026-12-01 17:42:17 UTC  CROP  P17 P17_c01.jpg scan_box=565,1170,706,1255 size=700x422
2026-12-01 17:42:19 UTC  CROP  P17 P17_c02.jpg scan_box=982,1164,1084,1262 size=700x673
2026-12-01 17:42:19 UTC  CROP  P17 P17_c03.jpg scan_box=1346,1158,1612,1263 size=700x276
2026-12-01 17:42:20 UTC  CROP  P21 P21_c01.jpg scan_box=324,1468,513,1540 size=700x267
2026-12-01 17:42:21 UTC  CROP  P21 P21_c02.jpg scan_box=666,1439,902,1531 size=700x273
2026-12-01 17:42:21 UTC  CROP  P28 P28_c01.jpg scan_box=342,1904,1040,2016 size=700x112
2026-12-01 17:43:46 UTC  READINGS  places=5 letters=9 seen_sha256=f9635b84760b8a3075e4ec579bd62cc0ad47eba6a170b66655bf54ba2a550bf5
2026-12-01 17:45:06 UTC  APPLY  places=5 changed=4 page_sha256=364de40d7657caa5225d5c8f9999817a6b1820d8a60367b4360d3e7a1d332fde answers_sha256=c6e4c55c1929b4d0bf4887c869364314319f8d2c77672f9c11433b8305400b28 unknown_commands=0
2026-12-01 17:45:06 UTC  DONE  all conditions hold
2026-12-01 18:05:59 UTC  DONE  all conditions hold
```
