# How the run worked: Q157x3_30_157-3_149

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_30_157-3_149

Page: cote 157-3, scan 149. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:49:41 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=37
2026-12-03 15:51:00 UTC  CROP  P02 P02_c01.jpg scan_box=189,178,382,262 size=700x305
2026-12-03 15:51:00 UTC  CROP  P10 P10_c01.jpg scan_box=1458,524,1659,620 size=700x334
2026-12-03 15:51:00 UTC  CROP  P11 P11_c01.jpg scan_box=370,646,661,778 size=700x318
2026-12-03 15:51:00 UTC  CROP  P12 P12_c01.jpg scan_box=1255,722,1488,819 size=700x291
2026-12-03 15:51:01 UTC  CROP  P17 P17_c01.jpg scan_box=311,1266,623,1415 size=700x334 on=G03
2026-12-03 15:51:01 UTC  CROP  P18 P18_c01.jpg scan_box=1009,1454,1199,1548 size=700x346
2026-12-03 15:51:01 UTC  CROP  P22 P22_c01.jpg scan_box=943,1634,1087,1719 size=700x413
2026-12-03 15:51:01 UTC  CROP  P27 P27_c01.jpg scan_box=297,2157,387,2233 size=700x591
2026-12-03 15:51:02 UTC  CROP  P38 P38_c01.jpg scan_box=3,1480,310,1787 size=700x700
2026-12-03 15:51:02 UTC  CROP  P38 P38_c02.jpg scan_box=294,1213,719,1480 size=700x440 on=G03
2026-12-03 15:51:02 UTC  CROP  P39 P39_c01.jpg scan_box=15,2046,401,2313 size=700x484
2026-12-03 15:51:03 UTC  CROP  P39 P39_c02.jpg scan_box=484,1771,990,2009 size=700x329 on=G03
2026-12-03 15:52:33 UTC  READINGS  places=10 letters=10 seen_sha256=81bcc0aaa720d6a4e7f7cdad0e23747576e9a1658fe39092bc567cc394fe8427
2026-12-03 15:55:03 UTC  CROP  X01 X01_c01.jpg scan_box=425,166,606,248 size=700x317 on=G01
2026-12-03 15:55:03 UTC  CROP  X02 X02_c01.jpg scan_box=508,1694,628,1773 size=700x461 on=G03
2026-12-03 15:55:03 UTC  CROP  X03 X03_c01.jpg scan_box=1208,2245,1345,2326 size=700x414 on=G04
2026-12-03 15:57:51 UTC  APPLY  places=10 changed=12 page_sha256=6c2953fc78314d9cf0974872dcf4d45aed6e153ef5160be63fc071e018e0c1d6 answers_sha256=4ce551afc3c0a531cf627115a6210eff5265a3f285c314ca046c1a7ff86c2885 unknown_commands=0
2026-12-03 15:57:51 UTC  DONE  all conditions hold
```
