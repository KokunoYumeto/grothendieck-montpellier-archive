# How the run worked: Q128_05_128_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q128_05_128_022

Page: cote 128, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:25:49 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=21
2026-12-02 11:26:46 UTC  CROP  P01 P01_c01.jpg scan_box=362,83,479,168 size=700x509
2026-12-02 11:26:46 UTC  CROP  P02 P02_c01.jpg scan_box=1365,64,1493,212 size=605x700
2026-12-02 11:26:46 UTC  CROP  P04 P04_c01.jpg scan_box=1006,181,1201,245 size=700x230
2026-12-02 11:26:46 UTC  CROP  P05 P05_c01.jpg scan_box=726,292,1001,376 size=700x214
2026-12-02 11:26:46 UTC  CROP  P08 P08_c01.jpg scan_box=653,650,1160,712 size=700x86
2026-12-02 11:26:47 UTC  CROP  P08 P08_c02.jpg scan_box=1311,609,1662,748 size=700x277
2026-12-02 11:26:47 UTC  CROP  P09 P09_c01.jpg scan_box=1300,834,1465,915 size=700x344
2026-12-02 11:26:47 UTC  CROP  P09 P09_c02.jpg scan_box=471,824,931,905 size=700x123
2026-12-02 11:26:47 UTC  CROP  P13 P13_c01.jpg scan_box=529,1402,733,1475 size=700x250
2026-12-02 11:26:47 UTC  CROP  P14 P14_c01.jpg scan_box=540,1499,751,1586 size=700x289
2026-12-02 11:26:47 UTC  CROP  P17 P17_c01.jpg scan_box=1195,1615,1407,1686 size=700x234
2026-12-02 11:26:48 UTC  CROP  P21 P21_c01.jpg scan_box=1328,1862,1622,1958 size=700x229 on=G04
2026-12-02 11:26:48 UTC  CROP  P22 P22_c01.jpg scan_box=30,1967,310,2150 size=700x458 on=page.jpg
2026-12-02 11:28:18 UTC  READINGS  places=12 letters=24 seen_sha256=c30c38e50b1db6556626274cc7957e4c6ae0eff586468cc54827ed197c649cc0
2026-12-02 11:29:28 UTC  CROP  P22 P22_c02.jpg scan_box=1155,2047,1671,2120 size=700x99 on=G05
2026-12-02 11:29:28 UTC  CROP  P22 P22_c03.jpg scan_box=576,1968,1198,2056 size=700x99 on=G05
2026-12-02 11:31:23 UTC  APPLY  places=12 changed=7 page_sha256=d8b3a08b5db5190a603d5a0cb95d2722f7aea753c699a584bb2ed03f20ebc2f3 answers_sha256=d429b3ec181647cd5495b563416fe22cdde905bf52d3b9b67c5276e3ab2b0cc4 unknown_commands=0
2026-12-02 11:31:23 UTC  DONE  all conditions hold
2026-12-02 12:03:35 UTC  APPLY  places=12 changed=7 page_sha256=0e59eca6046a9979a611193987f66ecb4b15e01cdcba05c234b7975aee5fcac3 answers_sha256=d429b3ec181647cd5495b563416fe22cdde905bf52d3b9b67c5276e3ab2b0cc4 unknown_commands=0
2026-12-02 12:03:35 UTC  DONE  all conditions hold
2026-12-02 12:10:22 UTC  DONE  all conditions hold
```
