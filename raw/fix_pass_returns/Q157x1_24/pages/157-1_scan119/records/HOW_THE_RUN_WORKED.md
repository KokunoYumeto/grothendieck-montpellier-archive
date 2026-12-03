# How the run worked: Q157x1_24_157-1_119

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_24_157-1_119

Page: cote 157-1, scan 119. Written by tools/done.py from out/progress.log, 2026-12-03 21:05:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 2 |
| kept, on a close-up | 3 |

Changed without a close-up: P06 (none (G02 x0.77)), P19 (none (G04 x0.65)).

## The log

```
2026-12-03 20:44:41 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=20
2026-12-03 20:46:07 UTC  CROP  P01 P01_c01.jpg scan_box=325,109,393,184 size=635x700
2026-12-03 20:46:07 UTC  CROP  P02 P02_c01.jpg scan_box=601,104,650,163 size=581x700
2026-12-03 20:46:07 UTC  CROP  P03 P03_c01.jpg scan_box=1051,101,1156,157 size=700x373
2026-12-03 20:46:07 UTC  CROP  P07 P07_c01.jpg scan_box=622,640,1033,770 size=700x221
2026-12-03 20:46:07 UTC  CROP  P10 P10_c01.jpg scan_box=1418,1106,1528,1183 size=700x490
2026-12-03 20:46:08 UTC  CROP  P12 P12_c01.jpg scan_box=411,1616,522,1699 size=700x523
2026-12-03 20:46:08 UTC  CROP  P13 P13_c01.jpg scan_box=1069,1694,1456,1805 size=700x201
2026-12-03 20:46:08 UTC  CROP  P13 P13_c02.jpg scan_box=627,1808,1105,1912 size=700x152
2026-12-03 20:46:08 UTC  CROP  P13 P13_c03.jpg scan_box=1092,1745,1663,1863 size=700x145
2026-12-03 20:46:08 UTC  CROP  P14 P14_c01.jpg scan_box=259,1982,709,2089 size=700x166
2026-12-03 20:46:09 UTC  CROP  P15 P15_c01.jpg scan_box=685,2053,967,2150 size=700x241
2026-12-03 20:46:09 UTC  CROP  P20 P20_c01.jpg scan_box=1447,2234,1536,2316 size=700x645
2026-12-03 20:47:22 UTC  CROP  P13 P13_c04.jpg scan_box=263,1857,772,1946 size=700x122
2026-12-03 20:48:17 UTC  READINGS  places=11 letters=11 seen_sha256=aaa431e6654683cb8cd044eeb8bbde519fd0cbe35ac0ba4e09f5662907daea3a
2026-12-03 20:50:11 UTC  CROP  X01 X01_c01.jpg scan_box=1319,2027,1502,2103 size=700x291 on=G04
2026-12-03 20:50:11 UTC  CROP  X02 X02_c01.jpg scan_box=592,2144,878,2259 size=700x281 on=G04
2026-12-03 20:51:19 UTC  APPLY  places=11 changed=10 page_sha256=8e4ecb7e87fe0f35369d4fed140d5fbc98ad460ee25febeade55c6035660a924 answers_sha256=9c2713e8d2daaecdbb84872ce21c75bc2f27821905559a01e9b1e900ef061feb unknown_commands=0
2026-12-03 20:51:19 UTC  DONE  all conditions hold
2026-12-03 21:05:07 UTC  DONE  all conditions hold
```
