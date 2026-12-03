# How the run worked: Q29_20_29_137

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_20_29_137

Page: cote 29, scan 137. Written by tools/done.py from out/progress.log, 2026-12-03 15:04:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 13 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:00:13 UTC  PLACES  places=18 pictures=5 his=1 placed_by_map=19
2026-12-03 15:01:21 UTC  CROP  P01 P01_c01.jpg scan_box=863,314,1045,372 size=700x223
2026-12-03 15:01:22 UTC  CROP  P02 P02_c01.jpg scan_box=703,391,792,477 size=700x676
2026-12-03 15:01:22 UTC  CROP  P03 P03_c01.jpg scan_box=260,502,342,575 size=700x623
2026-12-03 15:01:22 UTC  CROP  P04 P04_c01.jpg scan_box=1391,503,1480,582 size=700x621
2026-12-03 15:01:22 UTC  CROP  P05 P05_c01.jpg scan_box=622,586,1319,669 size=700x83
2026-12-03 15:01:22 UTC  CROP  P06 P06_c01.jpg scan_box=370,690,496,759 size=700x383
2026-12-03 15:01:23 UTC  CROP  P07 P07_c01.jpg scan_box=531,685,720,753 size=700x252
2026-12-03 15:01:23 UTC  CROP  P08 P08_c01.jpg scan_box=1039,884,1226,955 size=700x266
2026-12-03 15:01:23 UTC  CROP  P09 P09_c01.jpg scan_box=1227,1002,1484,1073 size=700x193
2026-12-03 15:01:23 UTC  CROP  P10 P10_c01.jpg scan_box=1209,1064,1404,1165 size=700x363
2026-12-03 15:01:24 UTC  CROP  P12 P12_c01.jpg scan_box=426,1338,531,1438 size=700x667
2026-12-03 15:01:24 UTC  CROP  P14 P14_c01.jpg scan_box=630,1563,926,1626 size=700x149
2026-12-03 15:01:24 UTC  CROP  P16 P16_c01.jpg scan_box=340,1631,1131,1727 size=700x85
2026-12-03 15:01:24 UTC  CROP  P17 P17_c01.jpg scan_box=706,1719,1337,1834 size=700x128
2026-12-03 15:01:24 UTC  CROP  P18 P18_c01.jpg scan_box=353,2039,451,2117 size=700x557
2026-12-03 15:01:25 UTC  CROP  P19 P19_c01.jpg scan_box=771,2030,1066,2115 size=700x202
2026-12-03 15:02:15 UTC  READINGS  places=18 letters=36 seen_sha256=ad593b29104ab7c73db6892b89976646e63b33cdc8c710da616fac20c22024e7
2026-12-03 15:03:03 UTC  CROP  X01 X01_c01.jpg scan_box=585,421,717,473 size=700x276 on=G01
2026-12-03 15:03:04 UTC  CROP  X02 X02_c01.jpg scan_box=870,413,1049,473 size=700x235 on=G01
2026-12-03 15:03:04 UTC  CROP  P18 P18_c02.jpg scan_box=1175,1974,1468,2035 size=700x146
2026-12-03 15:03:05 UTC  CROP  P17 P17_c02.jpg scan_box=890,1712,964,1771 size=700x558
2026-12-03 15:04:34 UTC  APPLY  places=18 changed=5 page_sha256=7c4c40693a282453ef75db0c6bf2a6297e5d13754c1c1e89fc52ae4722d613df answers_sha256=0941604c9da8590860c54240f4b929245c66a6286822cad183755e3d11376e51 unknown_commands=0
2026-12-03 15:04:34 UTC  DONE  all conditions hold
```
