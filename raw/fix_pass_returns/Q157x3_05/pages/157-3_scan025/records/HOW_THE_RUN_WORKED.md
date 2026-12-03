# How the run worked: Q157x3_05_157-3_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_05_157-3_025

Page: cote 157-3, scan 25. Written by tools/done.py from out/progress.log, 2026-12-03 16:17:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:56:47 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=24
2026-12-03 15:58:28 UTC  CROP  P01 P01_c01.jpg scan_box=350,108,530,209 size=700x393
2026-12-03 15:58:28 UTC  CROP  P06 P06_c01.jpg scan_box=355,798,436,871 size=700x631
2026-12-03 15:58:28 UTC  CROP  P08 P08_c01.jpg scan_box=840,776,1165,884 size=700x233
2026-12-03 15:58:29 UTC  CROP  P09 P09_c01.jpg scan_box=1372,778,1591,865 size=700x278
2026-12-03 15:58:29 UTC  CROP  P16 P16_c01.jpg scan_box=150,1661,619,1756 size=700x142
2026-12-03 15:58:29 UTC  CROP  P17 P17_c01.jpg scan_box=674,1606,1014,1724 size=700x243
2026-12-03 15:58:29 UTC  CROP  P19 P19_c01.jpg scan_box=1362,1691,1555,1775 size=700x305
2026-12-03 15:58:29 UTC  CROP  P20 P20_c01.jpg scan_box=771,1803,871,1879 size=700x532
2026-12-03 15:58:30 UTC  CROP  P21 P21_c01.jpg scan_box=870,1804,1044,1874 size=700x282
2026-12-03 15:58:30 UTC  CROP  P21 P21_c02.jpg scan_box=1250,1788,1468,1870 size=700x263
2026-12-03 15:58:30 UTC  CROP  P23 P23_c01.jpg scan_box=508,2072,625,2155 size=700x497
2026-12-03 15:58:30 UTC  CROP  P24 P24_c01.jpg scan_box=1334,2034,1638,2131 size=700x223
2026-12-03 15:58:31 UTC  CROP  P25 P25_c01.jpg scan_box=11,1513,407,2091 size=480x700 on=page.jpg
2026-12-03 15:58:31 UTC  CROP  P25 P25_c02.jpg scan_box=171,1354,538,1788 size=592x700 on=page.jpg
2026-12-03 15:58:31 UTC  CROP  P25 P25_c03.jpg scan_box=314,1171,670,1577 size=614x700 on=page.jpg
2026-12-03 16:01:29 UTC  READINGS  places=12 letters=12 seen_sha256=2a9309dfb258ac33b1d830179a6ead0891c564508696c092c71686f545086754
2026-12-03 16:06:01 UTC  APPLY  places=12 changed=9 page_sha256=12baa6b9bb4b98af63f687e19b744bf36354e1f6b25174b8edf038a62b614ead answers_sha256=ac29709efeb44be3584f4b4afaa8fa95b6ab49f05ac3c9173956ce7e166befac unknown_commands=0
2026-12-03 16:06:01 UTC  DONE  all conditions hold
2026-12-03 16:17:11 UTC  DONE  all conditions hold
```
