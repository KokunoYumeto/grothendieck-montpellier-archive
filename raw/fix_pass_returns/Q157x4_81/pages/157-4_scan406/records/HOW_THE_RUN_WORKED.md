# How the run worked: Q157x4_81_157-4_406

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_81_157-4_406

Page: cote 157-4, scan 406. Written by tools/done.py from out/progress.log, 2026-12-03 17:05:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:58:26 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=15
2026-12-03 16:59:29 UTC  CROP  P01 P01_c01.jpg scan_box=899,580,987,685 size=587x700
2026-12-03 16:59:29 UTC  CROP  P02 P02_c01.jpg scan_box=475,704,696,774 size=700x222
2026-12-03 16:59:30 UTC  CROP  P05 P05_c01.jpg scan_box=1407,440,1663,716 size=649x700 on=page.jpg
2026-12-03 16:59:30 UTC  CROP  P05 P05_c02.jpg scan_box=1311,763,1654,882 size=700x243
2026-12-03 16:59:30 UTC  CROP  P06 P06_c01.jpg scan_box=1177,1148,1473,1246 size=700x232 on=G03
2026-12-03 16:59:30 UTC  CROP  P07 P07_c01.jpg scan_box=268,1414,346,1475 size=700x547
2026-12-03 16:59:31 UTC  CROP  P08 P08_c01.jpg scan_box=432,1460,504,1540 size=630x700
2026-12-03 16:59:31 UTC  CROP  P09 P09_c01.jpg scan_box=705,1319,950,1535 size=700x617
2026-12-03 16:59:31 UTC  CROP  P09 P09_c02.jpg scan_box=1089,1315,1259,1457 size=700x585
2026-12-03 16:59:31 UTC  CROP  P10 P10_c01.jpg scan_box=294,1663,723,1795 size=700x215
2026-12-03 16:59:31 UTC  CROP  P11 P11_c01.jpg scan_box=98,1988,226,2148 size=560x700
2026-12-03 16:59:32 UTC  CROP  P12 P12_c01.jpg scan_box=674,1831,1149,2069 size=700x351
2026-12-03 16:59:32 UTC  CROP  P14 P14_c01.jpg scan_box=1307,2054,1635,2243 size=700x403
2026-12-03 16:59:32 UTC  CROP  P15 P15_c01.jpg scan_box=732,2226,1213,2330 size=700x151
2026-12-03 16:59:32 UTC  CROP  P16 P16_c01.jpg scan_box=1330,2229,1676,2336 size=700x216
2026-12-03 17:00:32 UTC  READINGS  places=13 letters=13 seen_sha256=76e6096a5d3ab3838621da3fc760135ab21cbfd6ecc50ecafa83c191fe48c32f
2026-12-03 17:02:30 UTC  CROP  P06 P06_c02.jpg scan_box=1024,1194,1195,1244 size=700x205 on=G03
2026-12-03 17:02:30 UTC  CROP  P14 P14_c02.jpg scan_box=1311,2118,1396,2288 size=350x700
2026-12-03 17:02:31 UTC  CROP  X01 X01_c01.jpg scan_box=212,1261,439,1351 size=700x278 on=G03
2026-12-03 17:05:08 UTC  APPLY  places=13 changed=12 page_sha256=804cb6dc61530fd8e613b37d1cab193be1b3902525b967b7939a5623d61f56fc answers_sha256=abf7bd9d982a9f0eb6b4083d81460e4b8b7d9727dc637a1fd6741289707757db unknown_commands=0
2026-12-03 17:05:08 UTC  DONE  all conditions hold
```
