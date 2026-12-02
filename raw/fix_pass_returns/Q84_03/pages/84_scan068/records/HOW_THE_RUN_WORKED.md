# How the run worked: Q84_03_84_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_03_84_068

Page: cote 84, scan 68. Written by tools/done.py from out/progress.log, 2026-12-02 13:00:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:21:17 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=11
2026-12-02 12:22:59 UTC  CROP  P01 P01_c01.jpg scan_box=935,51,1070,138 size=700x451
2026-12-02 12:22:59 UTC  CROP  P02 P02_c01.jpg scan_box=1354,200,1477,290 size=700x512
2026-12-02 12:22:59 UTC  CROP  P03 P03_c01.jpg scan_box=1010,277,1094,354 size=700x642
2026-12-02 12:22:59 UTC  CROP  P04 P04_c01.jpg scan_box=527,531,861,693 size=700x340
2026-12-02 12:23:00 UTC  CROP  P04 P04_c02.jpg scan_box=1231,533,1669,729 size=700x313
2026-12-02 12:23:00 UTC  CROP  P05 P05_c01.jpg scan_box=743,841,1095,1047 size=700x410
2026-12-02 12:23:00 UTC  CROP  P05 P05_c02.jpg scan_box=1101,853,1262,942 size=700x387
2026-12-02 12:23:00 UTC  CROP  P06 P06_c01.jpg scan_box=705,1315,1073,1587 size=700x517
2026-12-02 12:23:01 UTC  CROP  P07 P07_c01.jpg scan_box=1375,1627,1500,1711 size=700x470
2026-12-02 12:23:01 UTC  CROP  P08 P08_c01.jpg scan_box=1506,1615,1668,1720 size=700x454
2026-12-02 12:23:01 UTC  CROP  P09 P09_c01.jpg scan_box=265,1803,757,2019 size=700x307
2026-12-02 12:23:01 UTC  CROP  P09 P09_c02.jpg scan_box=880,1756,1376,1937 size=700x255
2026-12-02 12:23:02 UTC  CROP  P11 P11_c01.jpg scan_box=522,2132,863,2342 size=700x431
2026-12-02 12:23:02 UTC  CROP  P11 P11_c02.jpg scan_box=1101,2102,1420,2189 size=700x191
2026-12-02 12:23:02 UTC  CROP  P12 P12_c01.jpg scan_box=937,2175,1537,2321 size=700x170 on=G05
2026-12-02 12:24:34 UTC  READINGS  places=11 letters=21 seen_sha256=5c94125a35d16d4bb3dc077d77da8c69a9822cfe9063c5ad984623453d4af018
2026-12-02 12:26:12 UTC  CROP  P02 P02_c02.jpg scan_box=570,203,691,291 size=700x509
2026-12-02 12:26:12 UTC  CROP  P06 P06_c02.jpg scan_box=631,1256,896,1359 size=700x272
2026-12-02 12:26:12 UTC  CROP  X01 X01_c01.jpg scan_box=378,123,457,193 size=700x620 on=G01
2026-12-02 12:27:35 UTC  APPLY  places=11 changed=7 page_sha256=c638d00136277ab4e971d24c82ee18ab38125c9232af24018902599577b52831 answers_sha256=103a5daf8557a2aef891d2ffa647c0e9ed5b60943744677a300879b83da67786 unknown_commands=0
2026-12-02 12:27:36 UTC  DONE  all conditions hold
2026-12-02 13:00:04 UTC  DONE  all conditions hold
```
