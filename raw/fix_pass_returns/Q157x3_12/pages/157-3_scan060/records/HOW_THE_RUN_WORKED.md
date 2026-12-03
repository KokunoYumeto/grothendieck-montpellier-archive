# How the run worked: Q157x3_12_157-3_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_12_157-3_060

Page: cote 157-3, scan 60. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:53:10 UTC  PLACES  places=14 pictures=8 his=0 placed_by_map=29
2026-12-03 15:54:46 UTC  CROP  P02 P02_c01.jpg scan_box=966,224,1144,281 size=700x224
2026-12-03 15:54:46 UTC  CROP  P03 P03_c01.jpg scan_box=1289,281,1405,361 size=700x483
2026-12-03 15:54:46 UTC  CROP  P06 P06_c01.jpg scan_box=1270,423,1344,495 size=700x681
2026-12-03 15:54:47 UTC  CROP  P10 P10_c01.jpg scan_box=1432,600,1641,665 size=700x218
2026-12-03 15:54:47 UTC  CROP  P12 P12_c01.jpg scan_box=520,881,656,957 size=700x391
2026-12-03 15:54:47 UTC  CROP  P16 P16_c01.jpg scan_box=913,1171,978,1255 size=542x700
2026-12-03 15:54:47 UTC  CROP  P19 P19_c01.jpg scan_box=904,1582,1145,1663 size=700x235
2026-12-03 15:54:47 UTC  CROP  P20 P20_c01.jpg scan_box=1342,1624,1460,1705 size=700x481
2026-12-03 15:54:48 UTC  CROP  P21 P21_c01.jpg scan_box=1367,1694,1639,1772 size=700x201
2026-12-03 15:54:48 UTC  CROP  P22 P22_c01.jpg scan_box=887,1800,1161,1881 size=700x207
2026-12-03 15:54:48 UTC  CROP  P23 P23_c01.jpg scan_box=1109,1918,1311,1987 size=700x239
2026-12-03 15:54:48 UTC  CROP  P26 P26_c01.jpg scan_box=517,2144,787,2228 size=700x218
2026-12-03 15:54:48 UTC  CROP  P31 P31_c01.jpg scan_box=43,603,156,723 size=659x700 on=page.jpg
2026-12-03 15:54:48 UTC  CROP  P32 P32_c01.jpg scan_box=11,1550,315,1810 size=700x599 on=page.jpg
2026-12-03 15:56:39 UTC  CROP  P32 P32_c02.jpg scan_box=7,1741,287,1902 size=700x402 on=page.jpg
2026-12-03 15:56:39 UTC  CROP  P10 P10_c02.jpg scan_box=1435,606,1499,668 size=700x678
2026-12-03 15:56:41 UTC  CROP  X01 X01_c01.jpg scan_box=800,2199,925,2258 size=700x330 on=G05
2026-12-03 15:57:33 UTC  READINGS  places=14 letters=14 seen_sha256=d5d14ce56b7ba8d8016de8b2d963adc348c0f6628b18ee1ae4113decb35e40ed
2026-12-03 16:00:35 UTC  APPLY  places=14 changed=12 page_sha256=ce1c49a6d75c68cf5a614cfe90ebc0af220434bd8c98eca4eaff952dd0afb843 answers_sha256=83a3a33c0a8d25bdbd7abe6d26ba40d67e2548a304448cf91e980b637f6f404a unknown_commands=0
2026-12-03 16:00:35 UTC  DONE  all conditions hold
```
