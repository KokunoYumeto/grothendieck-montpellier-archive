# How the run worked: Q157x4_71_157-4_355

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_71_157-4_355

Page: cote 157-4, scan 355. Written by tools/done.py from out/progress.log, 2026-12-03 16:06:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |

Changed without a close-up: P11 (none (G02 x0.65)).

## The log

```
2026-12-03 15:45:53 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=16
2026-12-03 15:47:22 UTC  CROP  P03 P03_c01.jpg scan_box=1302,159,1403,233 size=700x513
2026-12-03 15:47:22 UTC  CROP  P04 P04_c01.jpg scan_box=869,248,1225,398 size=700x295
2026-12-03 15:47:23 UTC  CROP  P06 P06_c01.jpg scan_box=823,518,1267,623 size=700x166
2026-12-03 15:47:23 UTC  CROP  P07 P07_c01.jpg scan_box=1302,1104,1486,1193 size=700x339
2026-12-03 15:47:23 UTC  CROP  P08 P08_c01.jpg scan_box=262,1409,652,1560 size=700x271
2026-12-03 15:47:24 UTC  CROP  P09 P09_c01.jpg scan_box=1242,1315,1431,1479 size=700x607
2026-12-03 15:47:24 UTC  CROP  P12 P12_c01.jpg scan_box=1244,1699,1408,1786 size=700x371
2026-12-03 15:47:24 UTC  CROP  P13 P13_c01.jpg scan_box=1425,1671,1635,1800 size=700x430
2026-12-03 15:47:24 UTC  CROP  P15 P15_c01.jpg scan_box=1029,1854,1161,1960 size=700x562
2026-12-03 15:47:25 UTC  CROP  P17 P17_c01.jpg scan_box=20,1445,681,1946 size=700x531 on=G03
2026-12-03 15:47:25 UTC  CROP  P17 P17_c02.jpg scan_box=16,1876,617,2324 size=700x522 on=G03
2026-12-03 15:49:27 UTC  READINGS  places=9 letters=9 seen_sha256=a660764c2cd443bcf48397bdd40f48eb2d0571f27f1c41c20bb104cfeaa48969
2026-12-03 15:50:39 UTC  APPLY  places=9 changed=9 page_sha256=3abd616d9ef05b3b61b6920232c2fb04ffefeb7921f8de8940b35711db27da85 answers_sha256=0fe3da302bedc25899e6d881499b715495ef4ca18bcd9d802ef81b61143009bb unknown_commands=0
2026-12-03 15:50:39 UTC  DONE  all conditions hold
2026-12-03 16:06:18 UTC  DONE  all conditions hold
```
