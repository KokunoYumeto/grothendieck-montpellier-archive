# How the run worked: Q157x4_11_157-4_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_11_157-4_053

Page: cote 157-4, scan 53. Written by tools/done.py from out/progress.log, 2026-12-03 17:20:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:01:26 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=30
2026-12-03 17:02:26 UTC  CROP  P02 P02_c01.jpg scan_box=1142,113,1491,183 size=700x140
2026-12-03 17:02:26 UTC  CROP  P04 P04_c01.jpg scan_box=1103,196,1206,260 size=700x435
2026-12-03 17:02:26 UTC  CROP  P08 P08_c01.jpg scan_box=650,656,874,732 size=700x238
2026-12-03 17:02:27 UTC  CROP  P09 P09_c01.jpg scan_box=1141,705,1255,776 size=700x436
2026-12-03 17:02:27 UTC  CROP  P10 P10_c01.jpg scan_box=1115,779,1307,866 size=700x317
2026-12-03 17:02:27 UTC  CROP  P11 P11_c01.jpg scan_box=753,1027,869,1108 size=700x489
2026-12-03 17:02:28 UTC  CROP  P12 P12_c01.jpg scan_box=682,1126,855,1287 size=700x651
2026-12-03 17:02:28 UTC  CROP  P16 P16_c01.jpg scan_box=267,1731,911,1838 size=700x116 on=G04
2026-12-03 17:02:28 UTC  CROP  P18 P18_c01.jpg scan_box=268,1840,523,1923 size=700x228 on=G04
2026-12-03 17:02:29 UTC  CROP  P20 P20_c01.jpg scan_box=1343,1755,1481,1852 size=700x492 on=G04
2026-12-03 17:02:29 UTC  CROP  P24 P24_c01.jpg scan_box=990,2174,1238,2275 size=700x285
2026-12-03 17:02:29 UTC  CROP  P26 P26_c01.jpg scan_box=296,2295,694,2343 size=700x84
2026-12-03 17:02:30 UTC  CROP  P29 P29_c01.jpg scan_box=1106,2252,1245,2332 size=700x403
2026-12-03 17:02:30 UTC  CROP  P30 P30_c01.jpg scan_box=1187,2297,1303,2345 size=700x290
2026-12-03 17:03:47 UTC  CROP  P29 P29_c02.jpg scan_box=1384,2239,1535,2306 size=700x311
2026-12-03 17:04:08 UTC  READINGS  places=14 letters=14 seen_sha256=01d5e310c40b9f4028afd4f4c4931c30d92da7822d1d9c40034dd2cbbe48da1b
2026-12-03 17:06:29 UTC  CROP  P30 P30_c02.jpg scan_box=1280,2297,1393,2343 size=700x285
2026-12-03 17:06:29 UTC  CROP  X02 X02_c01.jpg scan_box=815,1647,894,1680 size=700x292 on=G04
2026-12-03 17:06:29 UTC  CROP  X03 X03_c01.jpg scan_box=813,2002,954,2050 size=700x238 on=G04
2026-12-03 17:07:36 UTC  APPLY  places=14 changed=15 page_sha256=e531b1718510bc78df2a952cf8e36df4c4b6b0fd87ef58ebff790ab7db25c0e4 answers_sha256=80a6b56c0211acdabecadfc32d8d1a16f3a0cecda88ff29191a1e4090926b250 unknown_commands=1
2026-12-03 17:07:37 UTC  DONE  all conditions hold
2026-12-03 17:08:32 UTC  APPLY  places=14 changed=15 page_sha256=bf5fe05c89534932181ecdeadcd7fe08bc962026860eca16e161b00cd66f6e90 answers_sha256=aed840f7aab2fb23dc32ae9897309c5a2c161967f91976ea983f9e11a4152701 unknown_commands=0
2026-12-03 17:08:32 UTC  DONE  all conditions hold
2026-12-03 17:20:56 UTC  DONE  all conditions hold
```
