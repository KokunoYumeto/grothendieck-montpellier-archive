# How the run worked: Q157x5_76_157-5_382

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_76_157-5_382

Page: cote 157-5, scan 382. Written by tools/done.py from out/progress.log, 2026-12-03 19:09:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:03:11 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=25
2026-12-03 19:04:03 UTC  CROP  P01 P01_c01.jpg scan_box=503,87,750,189 size=700x289
2026-12-03 19:04:03 UTC  CROP  P07 P07_c01.jpg scan_box=757,405,898,498 size=700x462
2026-12-03 19:04:04 UTC  CROP  P08 P08_c01.jpg scan_box=960,458,1225,631 size=700x457
2026-12-03 19:04:04 UTC  CROP  P10 P10_c01.jpg scan_box=232,781,538,881 size=700x229
2026-12-03 19:04:04 UTC  CROP  P12 P12_c01.jpg scan_box=596,1119,799,1278 size=700x548
2026-12-03 19:04:04 UTC  CROP  P15 P15_c01.jpg scan_box=806,1484,1001,1578 size=700x337
2026-12-03 19:04:04 UTC  CROP  P20 P20_c01.jpg scan_box=1422,1667,1664,1804 size=700x396
2026-12-03 19:04:04 UTC  CROP  P22 P22_c01.jpg scan_box=996,1880,1432,2007 size=700x204
2026-12-03 19:04:05 UTC  CROP  P23 P23_c01.jpg scan_box=245,2008,461,2150 size=700x460
2026-12-03 19:04:05 UTC  CROP  P24 P24_c01.jpg scan_box=399,2150,496,2214 size=700x462 on=G05
2026-12-03 19:04:05 UTC  CROP  P26 P26_c01.jpg scan_box=16,217,219,621 size=352x700 on=G01
2026-12-03 19:04:05 UTC  CROP  P27 P27_c01.jpg scan_box=30,1470,248,1845 size=407x700 on=G04
2026-12-03 19:05:59 UTC  READINGS  places=12 letters=12 seen_sha256=da325eacdff7388c8c8c764d36b2f3991156388730090da0b4c704304bd354b9
2026-12-03 19:07:31 UTC  CROP  P08 P08_c02.jpg scan_box=1063,658,1199,744 size=700x443 on=G02
2026-12-03 19:07:31 UTC  CROP  P12 P12_c02.jpg scan_box=255,1100,403,1236 size=700x643 on=page.jpg
2026-12-03 19:07:31 UTC  CROP  P18 P18_c01.jpg scan_box=1072,1584,1589,1698 size=700x154 on=G04
2026-12-03 19:09:43 UTC  APPLY  places=12 changed=9 page_sha256=df791bab2235112791da042547a34d05dab7ac1d282973399c93a83afd8435b6 answers_sha256=9f4596c288c523d054d59d5723f203b1c48a341fa4ce6a16b87060650124c369 unknown_commands=0
2026-12-03 19:09:43 UTC  DONE  all conditions hold
```
