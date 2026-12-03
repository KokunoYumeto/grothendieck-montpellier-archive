# How the run worked: Q157x5_20_157-5_103

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_20_157-5_103

Page: cote 157-5, scan 103. Written by tools/done.py from out/progress.log, 2026-12-03 18:36:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: P04 (none (G01 x0.80)).

## The log

```
2026-12-03 18:23:49 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=17
2026-12-03 18:24:37 UTC  CROP  P01 P01_c01.jpg scan_box=654,28,760,120 size=700x608
2026-12-03 18:24:37 UTC  CROP  P02 P02_c01.jpg scan_box=172,100,569,264 size=700x289 on=page.jpg
2026-12-03 18:24:37 UTC  CROP  P08 P08_c01.jpg scan_box=533,1001,621,1111 size=560x700
2026-12-03 18:24:37 UTC  CROP  P08 P08_c02.jpg scan_box=736,1005,850,1094 size=700x546
2026-12-03 18:24:37 UTC  CROP  P09 P09_c01.jpg scan_box=923,1150,1001,1248 size=557x700
2026-12-03 18:24:38 UTC  CROP  P11 P11_c01.jpg scan_box=714,1596,904,1686 size=700x332
2026-12-03 18:24:38 UTC  CROP  P12 P12_c01.jpg scan_box=294,1796,468,1894 size=700x394
2026-12-03 18:24:38 UTC  CROP  P15 P15_c01.jpg scan_box=495,1932,727,2027 size=700x287
2026-12-03 18:24:38 UTC  CROP  P15 P15_c02.jpg scan_box=1007,1882,1213,1978 size=700x326
2026-12-03 18:24:38 UTC  CROP  P17 P17_c01.jpg scan_box=1407,1991,1644,2077 size=700x254
2026-12-03 18:25:51 UTC  CROP  P03 P03_c01.jpg scan_box=1210,51,1660,188 size=700x213
2026-12-03 18:25:51 UTC  CROP  P15 P15_c03.jpg scan_box=298,1976,481,2060 size=700x321
2026-12-03 18:26:35 UTC  READINGS  places=10 letters=10 seen_sha256=ee6735582a00920004be27e824301da16c3e968802aa27e20c452b4e9245447d
2026-12-03 18:29:41 UTC  APPLY  places=10 changed=6 page_sha256=289546dc364ac01a0d3602e1c3557d677e7d3959b97d960dcac6b131b71f642c answers_sha256=06b716a154a7704d77b2ac7fca10e528133673c83e591dee0b01b2aec83d0c64 unknown_commands=0
2026-12-03 18:29:41 UTC  DONE  all conditions hold
2026-12-03 18:36:10 UTC  DONE  all conditions hold
```
