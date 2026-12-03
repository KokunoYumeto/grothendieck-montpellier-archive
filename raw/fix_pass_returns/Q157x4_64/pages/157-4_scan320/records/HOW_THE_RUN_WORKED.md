# How the run worked: Q157x4_64_157-4_320

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_64_157-4_320

Page: cote 157-4, scan 320. Written by tools/done.py from out/progress.log, 2026-12-03 15:53:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 1 |
| kept, on a close-up | 2 |

Changed without a close-up: P05 (none (G03 x0.62)).

## The log

```
2026-12-03 15:44:57 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=16
2026-12-03 15:46:19 UTC  CROP  P01 P01_c01.jpg scan_box=657,95,741,175 size=700x667
2026-12-03 15:46:20 UTC  CROP  P02 P02_c01.jpg scan_box=659,207,836,293 size=700x340
2026-12-03 15:46:20 UTC  CROP  P03 P03_c01.jpg scan_box=761,305,946,395 size=700x341
2026-12-03 15:46:21 UTC  CROP  P07 P07_c01.jpg scan_box=1563,1309,1648,1441 size=451x700
2026-12-03 15:46:22 UTC  CROP  P08 P08_c01.jpg scan_box=1337,1412,1583,1502 size=700x256
2026-12-03 15:46:22 UTC  CROP  P09 P09_c01.jpg scan_box=1169,1503,1330,1608 size=700x457
2026-12-03 15:46:22 UTC  CROP  P10 P10_c01.jpg scan_box=687,1634,829,1738 size=700x513 on=G04
2026-12-03 15:46:23 UTC  CROP  P11 P11_c01.jpg scan_box=441,1805,1188,1941 size=700x127
2026-12-03 15:46:23 UTC  CROP  P12 P12_c01.jpg scan_box=1458,1904,1576,1984 size=700x475
2026-12-03 15:46:24 UTC  CROP  P13 P13_c01.jpg scan_box=314,2053,602,2164 size=700x270
2026-12-03 15:46:24 UTC  CROP  P16 P16_c01.jpg scan_box=1310,2198,1667,2286 size=700x173
2026-12-03 15:47:06 UTC  CROP  P17 P17_c01.jpg scan_box=218,1095,864,1705 size=700x661 on=page.jpg
2026-12-03 15:47:06 UTC  CROP  P17 P17_c02.jpg scan_box=11,1449,625,2000 size=700x628 on=page.jpg
2026-12-03 15:47:06 UTC  CROP  P17 P17_c03.jpg scan_box=11,1864,430,2254 size=700x652 on=page.jpg
2026-12-03 15:48:50 UTC  CROP  P17 P17_c04.jpg scan_box=254,1406,466,1688 size=526x700 on=G03
2026-12-03 15:49:37 UTC  READINGS  places=13 letters=13 seen_sha256=9e61bd61fb0263de139f468f21e8a10a87e6a056c2144f19f502df6b13d65668
2026-12-03 15:52:02 UTC  CROP  X01 X01_c01.jpg scan_box=1124,2196,1242,2313 size=700x694 on=G04
2026-12-03 15:53:17 UTC  APPLY  places=13 changed=11 page_sha256=aef2bfd270e088925f068bfd483576b8842a26f69ceeee78d58d4c3bed9bb210 answers_sha256=cc22316776a7537c9fbe54b99d8d16106cd130164d5ec7dc7612c8dd3cabd29b unknown_commands=0
2026-12-03 15:53:17 UTC  DONE  all conditions hold
```
