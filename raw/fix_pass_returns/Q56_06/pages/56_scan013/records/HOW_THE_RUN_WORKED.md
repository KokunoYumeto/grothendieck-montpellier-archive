# How the run worked: Q56_06_56_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q56_06_56_013

Page: cote 56, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 12:59:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:33:17 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=11
2026-12-02 12:34:28 UTC  CROP  P01 P01_c01.jpg scan_box=536,13,934,126 size=700x199
2026-12-02 12:34:28 UTC  CROP  P02 P02_c01.jpg scan_box=738,251,986,359 size=700x305
2026-12-02 12:34:28 UTC  CROP  P02 P02_c02.jpg scan_box=281,185,430,351 size=628x700
2026-12-02 12:34:28 UTC  CROP  P03 P03_c01.jpg scan_box=24,498,439,612 size=700x192
2026-12-02 12:34:28 UTC  CROP  P03 P03_c02.jpg scan_box=437,496,858,623 size=700x211
2026-12-02 12:34:28 UTC  CROP  P05 P05_c01.jpg scan_box=163,904,747,1075 size=700x205
2026-12-02 12:34:29 UTC  CROP  P05 P05_c02.jpg scan_box=1397,870,1670,1003 size=700x341
2026-12-02 12:34:29 UTC  CROP  P06 P06_c01.jpg scan_box=709,967,814,1056 size=700x593 on=G02
2026-12-02 12:34:29 UTC  CROP  P07 P07_c01.jpg scan_box=522,1142,865,1228 size=700x176
2026-12-02 12:34:29 UTC  CROP  P07 P07_c02.jpg scan_box=526,1235,921,1319 size=700x149
2026-12-02 12:34:29 UTC  CROP  P11 P11_c01.jpg scan_box=650,1715,842,1819 size=700x379
2026-12-02 12:34:29 UTC  CROP  P11 P11_c02.jpg scan_box=652,1832,970,1947 size=700x253
2026-12-02 12:34:30 UTC  CROP  P11 P11_c03.jpg scan_box=1457,1687,1670,1927 size=621x700
2026-12-02 12:34:30 UTC  CROP  P12 P12_c01.jpg scan_box=1510,1929,1667,2073 size=700x642
2026-12-02 12:34:30 UTC  CROP  P13 P13_c01.jpg scan_box=1353,165,1662,278 size=700x256 on=G01
2026-12-02 12:34:30 UTC  CROP  P14 P14_c01.jpg scan_box=913,589,974,634 size=700x516 on=G02
2026-12-02 12:35:18 UTC  CROP  P02 P02_c03.jpg scan_box=732,175,905,257 size=700x332
2026-12-02 12:35:49 UTC  READINGS  places=10 letters=18 seen_sha256=5474735038ca768d28c0777e115415c712b3657c4ad23404e4d2a6e793002712
2026-12-02 12:38:03 UTC  CROP  X01 X01_c01.jpg scan_box=720,989,785,1054 size=700x700 on=G02
2026-12-02 12:38:03 UTC  CROP  X02 X02_c01.jpg scan_box=1424,1603,1592,1672 size=700x288 on=G04
2026-12-02 12:40:13 UTC  APPLY  places=10 changed=9 page_sha256=5dc73bb76f45c704866fe555bd90e3036a8d23bb478d954cb2344d964179aa10 answers_sha256=5a6877b0d120e46f7b3feb34ea480ce45cc57f5fe0d2f4810dafbdbfc05d980a unknown_commands=0
2026-12-02 12:40:13 UTC  DONE  all conditions hold
2026-12-02 12:59:22 UTC  DONE  all conditions hold
```
