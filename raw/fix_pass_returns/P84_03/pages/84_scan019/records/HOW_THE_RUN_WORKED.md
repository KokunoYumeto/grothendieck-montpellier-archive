# How the run worked: P84_03_84_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_03_84_019

Page: cote 84, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 08:43:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:22:44 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=19
2026-12-02 08:23:57 UTC  CROP  P01 P01_c01.jpg scan_box=483,45,836,167 size=700x242
2026-12-02 08:23:57 UTC  CROP  P01 P01_c02.jpg scan_box=1128,56,1461,240 size=700x387
2026-12-02 08:23:57 UTC  CROP  P02 P02_c01.jpg scan_box=1498,280,1654,388 size=700x485
2026-12-02 08:23:57 UTC  CROP  P03 P03_c01.jpg scan_box=454,572,609,656 size=700x379
2026-12-02 08:23:57 UTC  CROP  P04 P04_c01.jpg scan_box=973,453,1579,621 size=700x194
2026-12-02 08:23:57 UTC  CROP  P05 P05_c01.jpg scan_box=440,658,502,768 size=395x700
2026-12-02 08:23:57 UTC  CROP  P06 P06_c01.jpg scan_box=745,705,1033,828 size=700x299
2026-12-02 08:23:58 UTC  CROP  P07 P07_c01.jpg scan_box=458,939,585,1058 size=700x656
2026-12-02 08:23:58 UTC  CROP  P07 P07_c02.jpg scan_box=795,863,1063,980 size=700x306
2026-12-02 08:23:58 UTC  CROP  P08 P08_c01.jpg scan_box=520,1014,696,1123 size=700x434
2026-12-02 08:23:58 UTC  CROP  P08 P08_c02.jpg scan_box=814,977,1302,1126 size=700x214
2026-12-02 08:23:58 UTC  CROP  P09 P09_c01.jpg scan_box=208,1194,370,1289 size=700x410
2026-12-02 08:23:58 UTC  CROP  P10 P10_c01.jpg scan_box=415,1196,493,1279 size=658x700
2026-12-02 08:23:58 UTC  CROP  P11 P11_c01.jpg scan_box=1047,1095,1338,1187 size=700x221
2026-12-02 08:23:58 UTC  CROP  P12 P12_c01.jpg scan_box=281,1289,431,1379 size=700x420
2026-12-02 08:23:59 UTC  CROP  P13 P13_c01.jpg scan_box=602,1309,901,1483 size=700x407
2026-12-02 08:23:59 UTC  CROP  P13 P13_c02.jpg scan_box=933,1272,1306,1462 size=700x357
2026-12-02 08:23:59 UTC  CROP  P14 P14_c01.jpg scan_box=930,1542,1250,1738 size=700x429
2026-12-02 08:23:59 UTC  CROP  P15 P15_c01.jpg scan_box=247,1778,869,1892 size=700x128
2026-12-02 08:23:59 UTC  CROP  P17 P17_c01.jpg scan_box=1467,1708,1624,1797 size=700x397
2026-12-02 08:23:59 UTC  CROP  P18 P18_c01.jpg scan_box=631,1891,708,1955 size=700x582
2026-12-02 08:23:59 UTC  CROP  P19 P19_c01.jpg scan_box=738,2239,867,2322 size=700x450
2026-12-02 08:24:00 UTC  CROP  P19 P19_c02.jpg scan_box=1381,2199,1542,2282 size=700x361
2026-12-02 08:25:28 UTC  READINGS  places=18 letters=36 seen_sha256=20f5042d1d7e569df0902d6759c4a2c3be568df7ed8143cc1d80ca57e8b37277
2026-12-02 08:27:05 UTC  CROP  P06 P06_c02.jpg scan_box=874,708,1033,797 size=700x392
2026-12-02 08:27:05 UTC  CROP  P08 P08_c03.jpg scan_box=841,1017,998,1118 size=700x450
2026-12-02 08:38:26 UTC  APPLY  places=18 changed=6 page_sha256=6c9b4f067a319693be147193cb0ef12ffd89421a283525080914a9aa2e933090 answers_sha256=99f7d02f7bc5c07336bed2755ae672d5eb5b5e9766c1188a18f7a33e598fa73c unknown_commands=0
2026-12-02 08:38:26 UTC  DONE  all conditions hold
2026-12-02 08:39:00 UTC  DONE  all conditions hold
2026-12-02 08:41:44 UTC  DONE  all conditions hold
2026-12-02 08:43:25 UTC  APPLY  places=18 changed=6 page_sha256=6c9b4f067a319693be147193cb0ef12ffd89421a283525080914a9aa2e933090 answers_sha256=283a1743f6aa7cc18c7a1c680ed380ade49cc258cf2c2eadaa8f951934b5112d unknown_commands=0
2026-12-02 08:43:25 UTC  DONE  all conditions hold
2026-12-02 08:43:26 UTC  DONE  all conditions hold
```
