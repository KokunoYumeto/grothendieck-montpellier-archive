# How the run worked: P78_08_78_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_08_78_039

Page: cote 78, scan 39. Written by tools/done.py from out/progress.log, 2026-12-02 08:23:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:41:59 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=29
2026-12-01 18:42:38 UTC  CROP  P01 P01_c01.jpg scan_box=568,48,669,111 size=700x437
2026-12-01 18:42:38 UTC  CROP  P03 P03_c01.jpg scan_box=1242,225,1517,320 size=700x242
2026-12-01 18:42:39 UTC  CROP  P04 P04_c01.jpg scan_box=640,615,752,700 size=700x531
2026-12-01 18:42:39 UTC  CROP  P04 P04_c02.jpg scan_box=777,596,935,697 size=700x447
2026-12-01 18:42:39 UTC  CROP  P05 P05_c01.jpg scan_box=796,741,845,787 size=700x657
2026-12-01 18:42:40 UTC  CROP  P06 P06_c01.jpg scan_box=579,844,794,923 size=700x257
2026-12-01 18:42:40 UTC  CROP  P06 P06_c02.jpg scan_box=556,973,788,1061 size=700x266
2026-12-01 18:42:40 UTC  CROP  P06 P06_c03.jpg scan_box=819,978,1181,1061 size=700x160
2026-12-01 18:42:41 UTC  CROP  P06 P06_c04.jpg scan_box=1298,1036,1585,1112 size=700x185
2026-12-01 18:42:41 UTC  CROP  P07 P07_c01.jpg scan_box=1209,1115,1425,1198 size=700x269
2026-12-01 18:42:41 UTC  CROP  P08 P08_c01.jpg scan_box=1456,1120,1638,1191 size=700x273
2026-12-01 18:42:41 UTC  CROP  P09 P09_c01.jpg scan_box=352,1241,446,1321 size=700x596
2026-12-01 18:42:42 UTC  CROP  P10 P10_c01.jpg scan_box=980,1211,1124,1311 size=700x486
2026-12-01 18:42:43 UTC  CROP  P11 P11_c01.jpg scan_box=1219,1204,1325,1300 size=700x634
2026-12-01 18:42:44 UTC  CROP  P12 P12_c01.jpg scan_box=1365,1218,1636,1308 size=700x232
2026-12-01 18:43:09 UTC  CROP  P13 P13_c01.jpg scan_box=873,1292,1520,1432 size=700x151
2026-12-01 18:43:10 UTC  CROP  P14 P14_c01.jpg scan_box=512,1461,687,1564 size=700x412
2026-12-01 18:43:11 UTC  CROP  P16 P16_c01.jpg scan_box=1151,1446,1258,1539 size=700x608
2026-12-01 18:43:12 UTC  CROP  P17 P17_c01.jpg scan_box=355,1705,551,1800 size=700x339
2026-12-01 18:43:13 UTC  CROP  P21 P21_c01.jpg scan_box=968,1906,1299,2016 size=700x233
2026-12-01 18:43:14 UTC  CROP  P22 P22_c01.jpg scan_box=1517,1913,1590,1978 size=700x623
2026-12-01 18:43:15 UTC  CROP  P24 P24_c01.jpg scan_box=1228,2049,1407,2127 size=700x305
2026-12-01 18:43:15 UTC  CROP  P29 P29_c01.jpg scan_box=1399,2263,1501,2320 size=700x391
2026-12-02 07:57:43 UTC  CROP  P06 P06_c05.jpg scan_box=1059,969,1235,1058 size=700x354
2026-12-02 07:58:28 UTC  READINGS  places=19 letters=37 seen_sha256=60d1d716c1cd7819a18644b93bf42ee982a1dc9bb36583db973df822ab6e31f5
2026-12-02 08:00:32 UTC  APPLY  places=19 changed=6 page_sha256=015939616a5e72dea0b48f85458a8d31072f1747623bd20fe20262ae347b433f answers_sha256=8cf859756088d816189a132534d3bf6c6be52944e99647fce6830934a923cdae unknown_commands=0
2026-12-02 08:00:32 UTC  DONE  all conditions hold
2026-12-02 08:18:59 UTC  APPLY  places=19 changed=6 page_sha256=015939616a5e72dea0b48f85458a8d31072f1747623bd20fe20262ae347b433f answers_sha256=0a41e373e2fb9ebdc960423cbef1120483fad133deb2049943bbb2f22ace4a12 unknown_commands=0
2026-12-02 08:18:59 UTC  DONE  all conditions hold
2026-12-02 08:23:03 UTC  DONE  all conditions hold
```
