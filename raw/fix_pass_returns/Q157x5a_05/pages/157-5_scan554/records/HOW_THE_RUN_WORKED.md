# How the run worked: Q157x5a_05_157-5_554

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_05_157-5_554

Page: cote 157-5, scan 554. Written by tools/done.py from out/progress.log, 2026-12-03 15:53:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:44:09 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=19
2026-12-03 15:45:26 UTC  CROP  P01 P01_c01.jpg scan_box=591,151,748,226 size=700x334
2026-12-03 15:45:26 UTC  CROP  P02 P02_c01.jpg scan_box=1033,505,1201,618 size=700x471
2026-12-03 15:45:27 UTC  CROP  P02 P02_c02.jpg scan_box=685,632,1081,735 size=700x182
2026-12-03 15:45:27 UTC  CROP  P03 P03_c01.jpg scan_box=662,701,1079,827 size=700x212
2026-12-03 15:45:27 UTC  CROP  P03 P03_c02.jpg scan_box=1062,658,1228,763 size=700x443
2026-12-03 15:45:27 UTC  CROP  P05 P05_c01.jpg scan_box=1520,932,1635,1045 size=700x688
2026-12-03 15:45:28 UTC  CROP  P06 P06_c01.jpg scan_box=984,1172,1312,1301 size=700x275
2026-12-03 15:45:28 UTC  CROP  P07 P07_c01.jpg scan_box=449,1423,776,1529 size=700x227
2026-12-03 15:45:29 UTC  CROP  P10 P10_c01.jpg scan_box=1382,1444,1573,1539 size=700x348
2026-12-03 15:45:30 UTC  CROP  P13 P13_c01.jpg scan_box=717,1799,1008,1951 size=700x366
2026-12-03 15:45:30 UTC  CROP  P14 P14_c01.jpg scan_box=1532,1708,1663,1836 size=700x684 on=G04
2026-12-03 15:45:30 UTC  CROP  P15 P15_c01.jpg scan_box=271,2017,547,2115 size=700x249
2026-12-03 15:45:31 UTC  CROP  P16 P16_c01.jpg scan_box=1162,1900,1255,1988 size=700x662
2026-12-03 15:45:31 UTC  CROP  P18 P18_c01.jpg scan_box=1462,1999,1596,2109 size=700x575
2026-12-03 15:45:31 UTC  CROP  P19 P19_c01.jpg scan_box=641,2159,915,2259 size=700x255
2026-12-03 15:46:41 UTC  CROP  P03 P03_c03.jpg scan_box=867,701,983,796 size=700x573
2026-12-03 15:47:32 UTC  READINGS  places=13 letters=13 seen_sha256=17ccca117f4e3da025392efebd780180aa0e5b03cb4a0e178c1c8b5f98384510
2026-12-03 15:53:08 UTC  APPLY  places=13 changed=10 page_sha256=25e3f4985b7d386a35f189b521181eeca8094084fcc55a6a5b77bbd23243cd2a answers_sha256=3956f6f7fb25b38d9b068244b93f4bac7d470d18439df306e316dbc831ad9149 unknown_commands=0
2026-12-03 15:53:08 UTC  DONE  all conditions hold
2026-12-03 15:53:43 UTC  DONE  all conditions hold
```
