# How the run worked: Q138_06_138_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_06_138_031

Page: cote 138, scan 31. Written by tools/done.py from out/progress.log, 2026-12-02 12:11:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:35:56 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=21
2026-12-02 11:37:23 UTC  CROP  P01 P01_c01.jpg scan_box=577,115,904,190 size=700x161
2026-12-02 11:37:23 UTC  CROP  P02 P02_c01.jpg scan_box=508,202,598,255 size=700x412
2026-12-02 11:37:23 UTC  CROP  P04 P04_c01.jpg scan_box=1271,197,1386,268 size=700x432
2026-12-02 11:37:23 UTC  CROP  P05 P05_c01.jpg scan_box=606,248,713,326 size=700x510
2026-12-02 11:37:24 UTC  CROP  P06 P06_c01.jpg scan_box=761,277,870,322 size=700x289
2026-12-02 11:37:24 UTC  CROP  P07 P07_c01.jpg scan_box=643,396,954,466 size=700x158
2026-12-02 11:37:24 UTC  CROP  P08 P08_c01.jpg scan_box=238,493,420,567 size=700x285
2026-12-02 11:37:24 UTC  CROP  P09 P09_c01.jpg scan_box=798,487,985,576 size=700x333
2026-12-02 11:37:24 UTC  CROP  P10 P10_c01.jpg scan_box=1401,581,1500,666 size=700x601
2026-12-02 11:37:25 UTC  CROP  P12 P12_c01.jpg scan_box=975,785,1443,911 size=700x188
2026-12-02 11:37:25 UTC  CROP  P12 P12_c02.jpg scan_box=450,803,674,904 size=700x316
2026-12-02 11:37:25 UTC  CROP  P13 P13_c01.jpg scan_box=704,1396,1124,1532 size=700x227
2026-12-02 11:37:25 UTC  CROP  P14 P14_c01.jpg scan_box=653,1652,761,1741 size=700x577
2026-12-02 11:37:25 UTC  CROP  P17 P17_c01.jpg scan_box=1357,1776,1530,1838 size=700x251
2026-12-02 11:37:25 UTC  CROP  P18 P18_c01.jpg scan_box=1191,1855,1479,1950 size=700x231
2026-12-02 11:37:25 UTC  CROP  P21 P21_c01.jpg scan_box=280,2110,605,2247 size=700x295
2026-12-02 11:37:26 UTC  CROP  P22 P22_c01.jpg scan_box=867,18,1390,82 size=700x86 on=G01
2026-12-02 11:37:26 UTC  CROP  P22 P22_c02.jpg scan_box=1066,79,1612,199 size=700x154 on=G01
2026-12-02 11:37:26 UTC  CROP  X01 X01_c01.jpg scan_box=1519,598,1623,679 size=700x545 on=G02
2026-12-02 11:37:26 UTC  CROP  X02 X02_c01.jpg scan_box=931,1665,1043,1739 size=700x462 on=G05
2026-12-02 11:38:46 UTC  READINGS  places=17 letters=30 seen_sha256=b770082a9212eaaa1a041c7c35c96a48104c71c3d11d46e602ff7dfe8c883f90
2026-12-02 11:41:40 UTC  APPLY  places=17 changed=10 page_sha256=98ed518d5dead62eea90319184daed054fd6d70bad767ca1af544cfa5b73993e answers_sha256=43bb7871cf0ffa90c07f480b9ce9b3b41d18cc6ab046e38286859eb4c80bdc3a unknown_commands=0
2026-12-02 11:41:40 UTC  DONE  all conditions hold
2026-12-02 12:11:53 UTC  DONE  all conditions hold
```
