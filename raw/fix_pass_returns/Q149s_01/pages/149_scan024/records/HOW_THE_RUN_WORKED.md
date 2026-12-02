# How the run worked: Q149s_01_149_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_01_149_024

Page: cote 149, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 15:56:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 1 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: P18 (none (G04 x0.77)).

## The log

```
2026-12-02 15:44:07 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=18
2026-12-02 15:48:12 UTC  CROP  P01 P01_c01.jpg scan_box=280,72,597,181 size=700x241
2026-12-02 15:48:12 UTC  CROP  P02 P02_c01.jpg scan_box=903,78,1198,205 size=700x301
2026-12-02 15:48:13 UTC  CROP  P05 P05_c01.jpg scan_box=606,625,1243,810 size=700x203
2026-12-02 15:48:13 UTC  CROP  P06 P06_c01.jpg scan_box=794,1003,1078,1132 size=700x318
2026-12-02 15:48:14 UTC  CROP  P07 P07_c01.jpg scan_box=1120,1000,1242,1089 size=700x511
2026-12-02 15:48:14 UTC  CROP  P08 P08_c01.jpg scan_box=266,1296,576,1428 size=700x298 on=M01
2026-12-02 15:48:14 UTC  CROP  P09 P09_c01.jpg scan_box=683,1294,1321,1401 size=700x117
2026-12-02 15:48:15 UTC  CROP  P10 P10_c01.jpg scan_box=256,1440,683,1572 size=700x216 on=M01
2026-12-02 15:48:15 UTC  CROP  P11 P11_c01.jpg scan_box=672,1350,1083,1489 size=700x237
2026-12-02 15:48:16 UTC  CROP  P15 P15_c01.jpg scan_box=1362,2026,1567,2159 size=700x454
2026-12-02 15:48:16 UTC  CROP  P20 P20_c01.jpg scan_box=37,1290,525,1652 size=700x519
2026-12-02 15:48:16 UTC  CROP  P21 P21_c01.jpg scan_box=28,1551,387,1990 size=572x700
2026-12-02 15:48:17 UTC  CROP  P22 P22_c01.jpg scan_box=1384,1233,1668,1844 size=325x700 on=G03
2026-12-02 15:48:17 UTC  CROP  X01 X01_c01.jpg scan_box=480,931,659,1023 size=700x360 on=G03
2026-12-02 15:51:02 UTC  READINGS  places=15 letters=19 seen_sha256=111a7c6278ea3808085b8eb8464f4e8f2044f2275751c2e2e1af1480e8c191cc
2026-12-02 15:53:21 UTC  CROP  P21 P21_c02.jpg scan_box=28,1734,379,2132 size=617x700
2026-12-02 15:53:22 UTC  CROP  P11 P11_c02.jpg scan_box=1022,1349,1489,1448 size=700x148
2026-12-02 15:56:47 UTC  APPLY  places=15 changed=11 page_sha256=0157fd68b0bd36b230703b5f35a7e7cff565bc41f63e8b58021d3627dc994f95 answers_sha256=4bdf83956cccd54c371284ed04384740c202e97d5950b58e8bc59f363e222d10 unknown_commands=0
2026-12-02 15:56:47 UTC  DONE  all conditions hold
```
