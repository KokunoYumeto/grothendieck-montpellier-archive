# How the run worked: Q4_08_4_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q4_08_4_011

Page: cote 4, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 12:19:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:10:46 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=10
2026-12-02 12:11:56 UTC  CROP  P01 P01_c01.jpg scan_box=993,625,1335,709 size=700x172
2026-12-02 12:11:56 UTC  CROP  P02 P02_c01.jpg scan_box=223,686,399,749 size=700x251
2026-12-02 12:11:56 UTC  CROP  P03 P03_c01.jpg scan_box=1280,679,1658,752 size=700x135
2026-12-02 12:11:57 UTC  CROP  P04 P04_c01.jpg scan_box=229,898,447,967 size=700x222
2026-12-02 12:11:57 UTC  CROP  P04 P04_c02.jpg scan_box=1197,904,1358,979 size=700x326
2026-12-02 12:11:57 UTC  CROP  P06 P06_c01.jpg scan_box=1397,1270,1679,1333 size=700x156
2026-12-02 12:11:57 UTC  CROP  P07 P07_c01.jpg scan_box=861,1422,1327,1477 size=700x83
2026-12-02 12:11:58 UTC  CROP  P08 P08_c01.jpg scan_box=605,1479,923,1545 size=700x145
2026-12-02 12:11:58 UTC  CROP  P09 P09_c01.jpg scan_box=1331,1401,1536,1492 size=700x311
2026-12-02 12:11:58 UTC  CROP  P09 P09_c02.jpg scan_box=927,1474,1231,1565 size=700x210
2026-12-02 12:11:58 UTC  CROP  P10 P10_c01.jpg scan_box=1262,1702,1491,1787 size=700x260
2026-12-02 12:11:59 UTC  CROP  P10 P10_c02.jpg scan_box=531,1742,893,1807 size=700x126
2026-12-02 12:13:24 UTC  READINGS  places=9 letters=18 seen_sha256=39719ee2aaad6b2994c9f6d3e52d53116b352e124fcfdbf2d520113f30e26616
2026-12-02 12:18:09 UTC  APPLY  places=9 changed=7 page_sha256=34e7c52f0becbabd3038bbb6d352790aee11c2406c5dcdc90b261f728166f455 answers_sha256=c175756fa367a5ce0d9d8b2b4dc7b6686d96476900b6e6e661763d7057f2ee46 unknown_commands=0
2026-12-02 12:18:09 UTC  DONE  all conditions hold
2026-12-02 12:19:57 UTC  DONE  all conditions hold
```
