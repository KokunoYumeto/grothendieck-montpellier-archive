# How the run worked: Q157x1_47_157-1_239

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_47_157-1_239

Page: cote 157-1, scan 239. Written by tools/done.py from out/progress.log, 2026-12-03 16:26:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:02:10 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=28
2026-12-03 16:03:26 UTC  CROP  P02 P02_c01.jpg scan_box=985,51,1121,146 size=700x489
2026-12-03 16:03:26 UTC  CROP  P05 P05_c01.jpg scan_box=432,494,726,599 size=700x250
2026-12-03 16:03:27 UTC  CROP  P09 P09_c01.jpg scan_box=91,618,493,766 size=700x258
2026-12-03 16:03:27 UTC  CROP  P09 P09_c02.jpg scan_box=101,712,485,1005 size=700x534
2026-12-03 16:03:28 UTC  CROP  P11 P11_c01.jpg scan_box=1488,759,1628,864 size=700x525
2026-12-03 16:03:28 UTC  CROP  P12 P12_c01.jpg scan_box=642,832,909,983 size=700x396
2026-12-03 16:03:29 UTC  CROP  P17 P17_c01.jpg scan_box=298,1502,645,1616 size=700x230
2026-12-03 16:03:29 UTC  CROP  P28 P28_c01.jpg scan_box=1392,2232,1645,2324 size=700x255
2026-12-03 16:03:30 UTC  CROP  X01 X01_c01.jpg scan_box=1356,1649,1490,1724 size=700x392 on=G04
2026-12-03 16:04:54 UTC  CROP  P09 P09_c03.jpg scan_box=399,627,465,696 size=670x700
2026-12-03 16:05:57 UTC  READINGS  places=7 letters=7 seen_sha256=4f581fddfaad9ff8ec2bfec97ea34f6021c2f15da21b8295b90176afef32bfea
2026-12-03 16:07:02 UTC  CROP  X02 X02_c01.jpg scan_box=1138,1946,1486,2066 size=700x241 on=G05
2026-12-03 16:08:41 UTC  APPLY  places=7 changed=9 page_sha256=80aecd300741d7ff41af1cc1f5f4f1012b7b954545f0a8bb44b2cbfb5d0e23c2 answers_sha256=e993d471ec819518b7867aacc355ebdc974b4d54912263e755cdd3a2bdffdb57 unknown_commands=0
2026-12-03 16:08:41 UTC  DONE  all conditions hold
2026-12-03 16:26:34 UTC  DONE  all conditions hold
```
