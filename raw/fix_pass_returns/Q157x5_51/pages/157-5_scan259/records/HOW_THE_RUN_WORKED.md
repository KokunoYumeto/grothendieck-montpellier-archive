# How the run worked: Q157x5_51_157-5_259

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_51_157-5_259

Page: cote 157-5, scan 259. Written by tools/done.py from out/progress.log, 2026-12-03 16:16:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:58:02 UTC  PLACES  places=8 pictures=2 his=0 placed_by_map=29
2026-12-03 15:59:47 UTC  CROP  P11 P11_c01.jpg scan_box=448,1099,563,1181 size=700x499 on=G02
2026-12-03 15:59:47 UTC  CROP  P12 P12_c01.jpg scan_box=745,1034,943,1135 size=700x357 on=G02
2026-12-03 15:59:47 UTC  CROP  P13 P13_c01.jpg scan_box=902,1094,1142,1223 size=700x376 on=G02
2026-12-03 15:59:47 UTC  CROP  P16 P16_c01.jpg scan_box=268,1605,357,1682 size=700x606
2026-12-03 15:59:48 UTC  CROP  P18 P18_c01.jpg scan_box=1191,1649,1287,1710 size=700x445
2026-12-03 15:59:48 UTC  CROP  P25 P25_c01.jpg scan_box=725,1917,1141,2052 size=700x227
2026-12-03 15:59:48 UTC  CROP  P26 P26_c01.jpg scan_box=1108,1905,1670,2019 size=700x142
2026-12-03 15:59:48 UTC  CROP  P29 P29_c01.jpg scan_box=1509,2191,1681,2297 size=700x431
2026-12-03 15:59:48 UTC  CROP  P27 P27_c01.jpg scan_box=526,2039,766,2137 size=700x286 on=G02
2026-12-03 15:59:49 UTC  CROP  P23 P23_c01.jpg scan_box=889,1829,1240,1929 size=700x199 on=G02
2026-12-03 16:01:14 UTC  READINGS  places=8 letters=8 seen_sha256=34b9002aa6bb3e221da94bcd7beb5989df211aa8c9b350d249a4b655684053d1
2026-12-03 16:04:31 UTC  APPLY  places=8 changed=9 page_sha256=47a0535378f7611eae32155a9367b681d732631e7161c123f95b832df9e19579 answers_sha256=8bc4d7c3aafe13a45fd17962cf2f5088d3bdd609bdd96d2e8e97e9216f7568d9 unknown_commands=0
2026-12-03 16:04:31 UTC  DONE  all conditions hold
2026-12-03 16:05:22 UTC  DONE  all conditions hold
2026-12-03 16:16:18 UTC  DONE  all conditions hold
```
