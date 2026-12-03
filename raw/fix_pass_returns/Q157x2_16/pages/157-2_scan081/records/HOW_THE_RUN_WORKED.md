# How the run worked: Q157x2_16_157-2_081

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_16_157-2_081

Page: cote 157-2, scan 81. Written by tools/done.py from out/progress.log, 2026-12-03 16:08:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:53:54 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=14
2026-12-03 15:54:55 UTC  CROP  P01 P01_c01.jpg scan_box=1071,177,1476,277 size=700x173
2026-12-03 15:54:55 UTC  CROP  P02 P02_c01.jpg scan_box=827,395,1004,542 size=700x581
2026-12-03 15:54:55 UTC  CROP  P06 P06_c01.jpg scan_box=1362,1174,1617,1273 size=700x272
2026-12-03 15:54:56 UTC  CROP  P08 P08_c01.jpg scan_box=927,1701,1259,1809 size=700x228
2026-12-03 15:54:56 UTC  CROP  P10 P10_c01.jpg scan_box=718,1982,832,2071 size=700x546
2026-12-03 15:54:56 UTC  CROP  P12 P12_c01.jpg scan_box=743,2120,1001,2231 size=700x301
2026-12-03 15:54:56 UTC  CROP  P13 P13_c01.jpg scan_box=1017,2191,1142,2285 size=700x526
2026-12-03 15:54:56 UTC  CROP  P14 P14_c01.jpg scan_box=1140,2181,1358,2285 size=700x334
2026-12-03 15:55:49 UTC  READINGS  places=8 letters=8 seen_sha256=b5e61846ebf5d4b604a9df25d42f7c143856b121ff9850114f6e628978a70b1b
2026-12-03 15:57:25 UTC  CROP  P06 P06_c02.jpg scan_box=884,2043,1042,2123 size=700x354 on=G04
2026-12-03 15:57:25 UTC  CROP  P02 P02_c02.jpg scan_box=1043,498,1135,599 size=638x700 on=G02
2026-12-03 15:58:54 UTC  APPLY  places=8 changed=8 page_sha256=a0a569d8bcaf6092b732acd16bc17426583e4889aa3bd49892787593cfba2532 answers_sha256=a72ed3facd0e27b4431971fd24af8e2b3f0dce951300a79010b9119adb18fc24 unknown_commands=0
2026-12-03 15:58:54 UTC  DONE  all conditions hold
2026-12-03 16:08:07 UTC  DONE  all conditions hold
```
