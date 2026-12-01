# How the run worked: FIXA11_43_072

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA11_43_072

Page: cote 43, scan 72. Written by tools/done.py from out/progress.log, 2026-12-01 11:06:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:24:48 UTC  PLACES  places=6 pictures=1 his=0 placed_by_map=0
2026-12-01 10:25:27 UTC  CROP  P01 P01_c01.jpg scan_box=1188,1979,1525,2094 size=700x239 on=page.jpg
2026-12-01 10:25:28 UTC  CROP  P01 P01_c02.jpg scan_box=638,1975,1216,2094 size=700x144 on=page.jpg
2026-12-01 10:25:28 UTC  CROP  P01 P01_c03.jpg scan_box=118,1948,646,2113 size=700x219 on=page.jpg
2026-12-01 10:25:29 UTC  CROP  P02 P02_c01.jpg scan_box=1436,1891,1495,1948 size=700x676 on=G01
2026-12-01 10:25:29 UTC  CROP  P03 P03_c01.jpg scan_box=511,1872,685,1956 size=700x338 on=G01
2026-12-01 10:25:30 UTC  CROP  P03 P03_c02.jpg scan_box=723,1878,1289,1951 size=700x90 on=G01
2026-12-01 10:25:30 UTC  CROP  P04 P04_c01.jpg scan_box=1222,1706,1401,1798 size=700x360 on=G01
2026-12-01 10:25:31 UTC  CROP  P04 P04_c02.jpg scan_box=27,1650,394,1782 size=700x252 on=G01
2026-12-01 10:25:31 UTC  CROP  P05 P05_c01.jpg scan_box=1110,1595,1403,1699 size=700x248 on=G01
2026-12-01 10:25:31 UTC  CROP  P06 P06_c01.jpg scan_box=776,1494,1319,1601 size=700x138 on=page.jpg
2026-12-01 10:25:32 UTC  CROP  P06 P06_c02.jpg scan_box=126,1478,818,1609 size=700x133 on=page.jpg
2026-12-01 10:25:32 UTC  CROP  P06 P06_c03.jpg scan_box=1032,1436,1323,1525 size=700x214 on=page.jpg
2026-12-01 10:25:53 UTC  CROP  P05 P05_c02.jpg scan_box=1297,1595,1398,1693 size=700x679 on=G01
2026-12-01 10:25:53 UTC  CROP  P05 P05_c03.jpg scan_box=781,1592,1211,1698 size=700x173 on=G01
2026-12-01 10:25:54 UTC  CROP  P03 P03_c03.jpg scan_box=99,1855,526,1948 size=700x152 on=G01
2026-12-01 10:25:54 UTC  CROP  P03 P03_c04.jpg scan_box=762,1812,1302,1886 size=700x96 on=G01
2026-12-01 10:25:55 UTC  CROP  P06 P06_c04.jpg scan_box=191,1571,775,1657 size=700x103 on=G01
2026-12-01 10:25:55 UTC  CROP  P06 P06_c05.jpg scan_box=141,1513,719,1582 size=700x84 on=page.jpg
2026-12-01 10:26:12 UTC  READINGS  places=6 letters=12 seen_sha256=f3f7ac22e94932707b6e82e3fd548f251949448e9afc31d04ae94e013d314700
2026-12-01 10:26:49 UTC  APPLY  places=6 changed=6 page_sha256=8d7bf31bf948f2c98968df31a9c400dd74a88da2e9bc7ba636d75e47132278df answers_sha256=7b738183555e9f40e9288ffb69c1ca48de29b8e465b3ec278e332b0fb97b7536 unknown_commands=0
2026-12-01 10:27:04 UTC  DONE  all conditions hold
2026-12-01 11:06:01 UTC  DONE  all conditions hold
```
