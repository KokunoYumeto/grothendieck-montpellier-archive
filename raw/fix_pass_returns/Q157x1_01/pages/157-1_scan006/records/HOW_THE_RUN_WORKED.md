# How the run worked: Q157x1_01_157-1_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_01_157-1_006

Page: cote 157-1, scan 6. Written by tools/done.py from out/progress.log, 2026-12-03 16:24:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:02:43 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=27
2026-12-03 16:04:17 UTC  CROP  P01 P01_c01.jpg scan_box=651,133,778,214 size=700x446
2026-12-03 16:04:17 UTC  CROP  P02 P02_c01.jpg scan_box=1376,139,1430,220 size=467x700
2026-12-03 16:04:18 UTC  CROP  P03 P03_c01.jpg scan_box=792,266,1372,344 size=700x94
2026-12-03 16:04:18 UTC  CROP  P04 P04_c01.jpg scan_box=384,339,568,410 size=700x270
2026-12-03 16:04:18 UTC  CROP  P05 P05_c01.jpg scan_box=1134,327,1433,393 size=700x155
2026-12-03 16:04:18 UTC  CROP  P09 P09_c01.jpg scan_box=1212,629,1639,701 size=700x118
2026-12-03 16:04:19 UTC  CROP  P11 P11_c01.jpg scan_box=509,912,659,999 size=700x406
2026-12-03 16:04:19 UTC  CROP  P12 P12_c01.jpg scan_box=238,966,795,1062 size=700x121
2026-12-03 16:04:19 UTC  CROP  P15 P15_c01.jpg scan_box=1086,1133,1389,1211 size=700x180
2026-12-03 16:04:19 UTC  CROP  P17 P17_c01.jpg scan_box=265,1304,958,1439 size=700x136
2026-12-03 16:04:20 UTC  CROP  P21 P21_c01.jpg scan_box=646,1642,832,1736 size=700x354
2026-12-03 16:04:20 UTC  CROP  P22 P22_c01.jpg scan_box=1442,1548,1652,1635 size=700x290
2026-12-03 16:04:20 UTC  CROP  P23 P23_c01.jpg scan_box=514,1801,784,1889 size=700x228
2026-12-03 16:04:20 UTC  CROP  P28 P28_c01.jpg scan_box=727,12,907,96 size=700x327 on=page.jpg
2026-12-03 16:06:09 UTC  CROP  P03 P03_c02.jpg scan_box=1149,249,1379,363 size=700x347
2026-12-03 16:06:41 UTC  READINGS  places=13 letters=13 seen_sha256=d723dc01be1754bb3d74b1b3df8674a255d0add64997db740f6e381ee5f266fd
2026-12-03 16:08:17 UTC  CROP  X01 X01_c01.jpg scan_box=408,1243,699,1325 size=700x197 on=G04
2026-12-03 16:08:18 UTC  CROP  X02 X02_c01.jpg scan_box=1416,1738,1658,1849 size=700x321 on=G04
2026-12-03 16:08:18 UTC  CROP  X03 X03_c01.jpg scan_box=1304,1844,1612,1934 size=700x205 on=G04
2026-12-03 16:08:18 UTC  CROP  X04 X04_c01.jpg scan_box=1069,1154,1618,1304 size=700x191 on=G03
2026-12-03 16:12:54 UTC  CROP  X05 X05_c01.jpg scan_box=279,1312,668,1443 size=700x236 on=G03
2026-12-03 16:12:54 UTC  CROP  X06 X06_c01.jpg scan_box=1372,935,1669,1026 size=700x214 on=G04
2026-12-03 16:15:47 UTC  APPLY  places=13 changed=14 page_sha256=34a8331ffece05ed3bb6c6b074b1f3fe35a175be562831a77325bb4ffd1f9ed3 answers_sha256=10e2a1d71ee8f3fca0b9a39163cb782e4dc477e76388f54b1c848fd50f31b10c unknown_commands=0
2026-12-03 16:15:47 UTC  DONE  all conditions hold
2026-12-03 16:24:36 UTC  DONE  all conditions hold
```
