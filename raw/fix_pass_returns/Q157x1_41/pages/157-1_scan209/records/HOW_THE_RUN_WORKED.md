# How the run worked: Q157x1_41_157-1_209

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_41_157-1_209

Page: cote 157-1, scan 209. Written by tools/done.py from out/progress.log, 2026-12-03 16:24:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:57:20 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=19
2026-12-03 15:59:59 UTC  CROP  P01 P01_c01.jpg scan_box=210,18,630,162 size=700x240
2026-12-03 15:59:59 UTC  CROP  P02 P02_c01.jpg scan_box=1198,41,1413,130 size=700x290
2026-12-03 16:00:00 UTC  CROP  P03 P03_c01.jpg scan_box=1105,146,1467,220 size=700x143
2026-12-03 16:00:00 UTC  CROP  P06 P06_c01.jpg scan_box=804,518,1009,593 size=700x256
2026-12-03 16:00:00 UTC  CROP  P08 P08_c01.jpg scan_box=647,623,897,705 size=700x230
2026-12-03 16:00:00 UTC  CROP  P13 P13_c01.jpg scan_box=1204,1171,1354,1274 size=700x481
2026-12-03 16:00:00 UTC  CROP  P15 P15_c01.jpg scan_box=885,1745,1016,1820 size=700x401
2026-12-03 16:00:01 UTC  CROP  P17 P17_c01.jpg scan_box=1172,1878,1348,1967 size=700x354
2026-12-03 16:00:01 UTC  CROP  P20 P20_c01.jpg scan_box=24,1516,430,1986 size=605x700
2026-12-03 16:00:01 UTC  CROP  P20 P20_c02.jpg scan_box=23,1912,390,2331 size=613x700
2026-12-03 16:00:02 UTC  CROP  P20 P20_c03.jpg scan_box=299,1606,851,2067 size=700x585
2026-12-03 16:01:56 UTC  READINGS  places=9 letters=9 seen_sha256=751b2d1712e0e940028f6159356362179066121feb184f0b99931e326a9eedde
2026-12-03 16:04:27 UTC  CROP  P20 P20_c04.jpg scan_box=149,1945,567,2331 size=700x646
2026-12-03 16:04:27 UTC  CROP  X01 X01_c01.jpg scan_box=612,2034,756,2106 size=700x350 on=G04
2026-12-03 16:04:28 UTC  CROP  X02 X02_c01.jpg scan_box=1524,1917,1670,1983 size=700x316 on=G04
2026-12-03 16:04:28 UTC  CROP  X03 X03_c01.jpg scan_box=523,2153,669,2215 size=700x297 on=G04
2026-12-03 16:05:35 UTC  CROP  P12 P12_c01.jpg scan_box=704,1083,1338,1214 size=700x145 on=G03
2026-12-03 16:07:17 UTC  APPLY  places=9 changed=9 page_sha256=e15d18ce38743a7b944b191d5002e1cb9c8c567004ba3ec3551edd23fa35fdb7 answers_sha256=4c9272f3f982b4e99cae76348ae85d6d2393bbb1c3906950a7562af799e4be75 unknown_commands=1
2026-12-03 16:07:17 UTC  DONE  all conditions hold
2026-12-03 16:07:39 UTC  APPLY  places=9 changed=9 page_sha256=16f171f29630b3ed6e9bcf1ec80e5bf5f9574461ee3151352a48e12f6ffb1e04 answers_sha256=635e0edb0bf752b3353e81755d3442f4396687a0db1f8e905abddd6e49c25f2f unknown_commands=0
2026-12-03 16:07:39 UTC  DONE  all conditions hold
2026-12-03 16:16:40 UTC  APPLY  places=9 changed=9 page_sha256=16f171f29630b3ed6e9bcf1ec80e5bf5f9574461ee3151352a48e12f6ffb1e04 answers_sha256=567b1d1b951e935ad59528617064fb0265ca2e314c703c5e7c76e659593f5eab unknown_commands=0
2026-12-03 16:16:40 UTC  DONE  all conditions hold
2026-12-03 16:24:00 UTC  DONE  all conditions hold
```
