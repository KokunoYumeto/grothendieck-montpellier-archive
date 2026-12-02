# How the run worked: Q80_09_80_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_09_80_054

Page: cote 80, scan 54. Written by tools/done.py from out/progress.log, 2026-12-02 12:12:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:55:27 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=24
2026-12-02 11:56:44 UTC  CROP  P01 P01_c01.jpg scan_box=294,37,702,127 size=700x154
2026-12-02 11:56:44 UTC  CROP  P03 P03_c01.jpg scan_box=312,230,399,302 size=700x579
2026-12-02 11:56:44 UTC  CROP  P04 P04_c01.jpg scan_box=535,196,976,319 size=700x195
2026-12-02 11:56:45 UTC  CROP  P05 P05_c01.jpg scan_box=1024,213,1152,292 size=700x432
2026-12-02 11:56:45 UTC  CROP  P06 P06_c01.jpg scan_box=804,314,908,386 size=700x485
2026-12-02 11:56:45 UTC  CROP  P07 P07_c01.jpg scan_box=304,411,404,476 size=700x455
2026-12-02 11:56:45 UTC  CROP  P09 P09_c01.jpg scan_box=1188,408,1353,497 size=700x378 on=G02
2026-12-02 11:56:45 UTC  CROP  P10 P10_c01.jpg scan_box=1489,495,1612,559 size=700x364
2026-12-02 11:56:46 UTC  CROP  P12 P12_c01.jpg scan_box=1285,779,1400,879 size=700x609
2026-12-02 11:56:46 UTC  CROP  P16 P16_c01.jpg scan_box=1024,984,1537,1058 size=700x101
2026-12-02 11:56:46 UTC  CROP  P17 P17_c01.jpg scan_box=1384,1012,1660,1117 size=700x266
2026-12-02 11:56:46 UTC  CROP  P18 P18_c01.jpg scan_box=464,1199,869,1313 size=700x197
2026-12-02 11:56:46 UTC  CROP  P19 P19_c01.jpg scan_box=1292,1408,1427,1493 size=700x441
2026-12-02 11:56:46 UTC  CROP  P20 P20_c01.jpg scan_box=1060,1633,1442,1722 size=700x163
2026-12-02 11:56:47 UTC  CROP  P21 P21_c01.jpg scan_box=1267,1784,1654,1884 size=700x181
2026-12-02 11:56:47 UTC  CROP  P22 P22_c01.jpg scan_box=1040,1910,1296,2010 size=700x273
2026-12-02 11:56:47 UTC  CROP  P23 P23_c01.jpg scan_box=599,2191,810,2276 size=700x282
2026-12-02 11:56:47 UTC  CROP  P24 P24_c01.jpg scan_box=1471,2098,1598,2202 size=700x573
2026-12-02 11:56:47 UTC  CROP  P25 P25_c01.jpg scan_box=25,803,523,1195 size=700x551 on=G03
2026-12-02 11:57:52 UTC  CROP  P25 P25_c02.jpg scan_box=256,805,523,924 size=700x312 on=G03
2026-12-02 11:58:23 UTC  READINGS  places=19 letters=37 seen_sha256=94f2424875cebc854b46db756206ba2a15f3f88239daf6c4a1686d4f9b0e9a4f
2026-12-02 11:59:25 UTC  CROP  P12 P12_c02.jpg scan_box=1160,805,1252,870 size=700x495
2026-12-02 12:01:57 UTC  APPLY  places=19 changed=5 page_sha256=74d2cf8027ed1b4896c4cd7eba79ebbfed43970ca31ea9679520d244f4bd2ff8 answers_sha256=58ecc2df51ecf6f8d7b2daeddd94fcda38a4132f42d659b60b2ccafa4e21b904 unknown_commands=0
2026-12-02 12:01:57 UTC  DONE  all conditions hold
2026-12-02 12:12:56 UTC  DONE  all conditions hold
```
