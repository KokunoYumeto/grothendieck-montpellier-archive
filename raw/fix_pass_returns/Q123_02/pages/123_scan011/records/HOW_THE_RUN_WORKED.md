# How the run worked: Q123_02_123_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q123_02_123_011

Page: cote 123, scan 11. Written by tools/done.py from out/progress.log, 2026-12-03 19:00:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 4 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 9 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 3 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:56:36 UTC  PLACES  places=17 pictures=4 his=4 placed_by_map=28
2026-12-03 18:57:26 UTC  CROP  P01 P01_c01.jpg scan_box=177,61,410,143 size=700x246
2026-12-03 18:57:27 UTC  CROP  P03 P03_c01.jpg scan_box=915,128,985,215 size=563x700
2026-12-03 18:57:27 UTC  CROP  P04 P04_c01.jpg scan_box=745,215,1062,294 size=700x174
2026-12-03 18:57:27 UTC  CROP  P08 P08_c01.jpg scan_box=1388,305,1452,378 size=614x700
2026-12-03 18:57:27 UTC  CROP  P10 P10_c01.jpg scan_box=260,463,643,569 size=700x194
2026-12-03 18:57:27 UTC  CROP  P11 P11_c01.jpg scan_box=1086,539,1316,613 size=700x225
2026-12-03 18:57:27 UTC  CROP  P12 P12_c01.jpg scan_box=511,623,992,721 size=700x143
2026-12-03 18:57:27 UTC  CROP  P12 P12_c02.jpg scan_box=615,701,1281,766 size=700x68
2026-12-03 18:57:27 UTC  CROP  P13 P13_c01.jpg scan_box=1220,782,1342,842 size=700x344
2026-12-03 18:57:28 UTC  CROP  P14 P14_c01.jpg scan_box=246,1007,451,1146 size=700x475
2026-12-03 18:57:28 UTC  CROP  P15 P15_c01.jpg scan_box=272,1140,459,1207 size=700x251
2026-12-03 18:57:28 UTC  CROP  P17 P17_c01.jpg scan_box=1436,1135,1513,1174 size=700x355
2026-12-03 18:57:28 UTC  CROP  P20 P20_c01.jpg scan_box=1431,1216,1649,1276 size=700x193
2026-12-03 18:57:28 UTC  CROP  P22 P22_c01.jpg scan_box=1127,1464,1185,1517 size=700x640
2026-12-03 18:57:28 UTC  CROP  P23 P23_c01.jpg scan_box=986,1546,1223,1610 size=700x189
2026-12-03 18:57:29 UTC  CROP  P25 P25_c01.jpg scan_box=222,1717,585,1853 size=700x262
2026-12-03 18:57:29 UTC  CROP  P29 P29_c01.jpg scan_box=41,2052,113,2122 size=700x681 on=G04
2026-12-03 18:57:29 UTC  CROP  P30 P30_c01.jpg scan_box=1255,2045,1655,2128 size=700x145 on=G04
2026-12-03 18:58:33 UTC  READINGS  places=17 letters=34 seen_sha256=b8b550ece6c5d8d30dbf98b62c9d66ee94ce3416784e55a4c1c39b0621423816
2026-12-03 18:58:49 UTC  CROP  P12 P12_c03.jpg scan_box=502,617,1032,759 size=700x188
2026-12-03 18:58:49 UTC  CROP  P13 P13_c02.jpg scan_box=1236,763,1391,839 size=700x343
2026-12-03 18:58:49 UTC  CROP  P29 P29_c02.jpg scan_box=1247,2036,1655,2128 size=700x158 on=G04
2026-12-03 18:58:49 UTC  CROP  P30 P30_c02.jpg scan_box=503,623,1027,758 size=700x180 on=G02
2026-12-03 19:00:52 UTC  APPLY  places=17 changed=3 page_sha256=0eb3892a82a94e23de94b91bc30b20240a92c8a232f25dce2ba9edcacf0f0327 answers_sha256=8ab9f3c26d24d2e0de9a523eb8f4c7d251d8d90fbee86fc973368d4f9bc8fb9c unknown_commands=0
2026-12-03 19:00:52 UTC  DONE  all conditions hold
```
