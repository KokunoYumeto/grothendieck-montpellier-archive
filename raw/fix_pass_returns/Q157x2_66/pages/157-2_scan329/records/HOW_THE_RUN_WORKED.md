# How the run worked: Q157x2_66_157-2_329

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_66_157-2_329

Page: cote 157-2, scan 329. Written by tools/done.py from out/progress.log, 2026-12-03 16:07:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:45:39 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=19
2026-12-03 15:46:32 UTC  CROP  P01 P01_c01.jpg scan_box=1170,63,1541,184 size=700x228
2026-12-03 15:46:32 UTC  CROP  P08 P08_c01.jpg scan_box=1055,566,1124,624 size=700x588
2026-12-03 15:46:32 UTC  CROP  P12 P12_c01.jpg scan_box=1417,739,1494,823 size=642x700
2026-12-03 15:46:33 UTC  CROP  P13 P13_c01.jpg scan_box=500,1004,594,1106 size=645x700
2026-12-03 15:46:33 UTC  CROP  P15 P15_c01.jpg scan_box=1294,1789,1419,1854 size=700x364
2026-12-03 15:46:34 UTC  CROP  P16 P16_c01.jpg scan_box=736,1841,1370,1979 size=700x152
2026-12-03 15:46:34 UTC  CROP  P20 P20_c01.jpg scan_box=1209,900,1658,1144 size=700x380 on=G03
2026-12-03 15:46:34 UTC  CROP  P19 P19_c01.jpg scan_box=462,2234,688,2329 size=700x294 on=G04
2026-12-03 15:47:27 UTC  CROP  P13 P13_c02.jpg scan_box=254,1069,350,1138 size=700x503
2026-12-03 15:48:07 UTC  READINGS  places=7 letters=7 seen_sha256=88ce62508a28018304c22a581da2d84a073f3eb8e6bc51801a72af4bafd8ef1c
2026-12-03 15:49:51 UTC  APPLY  places=7 changed=2 page_sha256=d95822287d8cbcb58ba27eea4639683a773ff4dad9f79853d16033ac389bb039 answers_sha256=46349636b74eb8497bc0756456629a32fc7fc519229c6d6886cd976b1715cdaf unknown_commands=0
2026-12-03 15:49:51 UTC  DONE  all conditions hold
2026-12-03 16:07:40 UTC  DONE  all conditions hold
```
