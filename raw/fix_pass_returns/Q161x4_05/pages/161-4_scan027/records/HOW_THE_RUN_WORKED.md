# How the run worked: Q161x4_05_161-4_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x4_05_161-4_027

Page: cote 161-4, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 09:51:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:18:35 UTC  PLACES  places=17 pictures=7 his=0 placed_by_map=30
2026-12-02 09:19:59 UTC  CROP  P01 P01_c01.jpg scan_box=632,15,1175,74 size=700x76
2026-12-02 09:20:00 UTC  CROP  P05 P05_c01.jpg scan_box=390,215,577,278 size=700x236
2026-12-02 09:20:00 UTC  CROP  P09 P09_c01.jpg scan_box=195,317,510,424 size=700x238
2026-12-02 09:20:00 UTC  CROP  P17 P17_c01.jpg scan_box=369,676,770,895 size=700x382 on=G03
2026-12-02 09:20:00 UTC  CROP  P18 P18_c01.jpg scan_box=857,745,1226,943 size=700x376 on=G03
2026-12-02 09:20:00 UTC  CROP  P19 P19_c01.jpg scan_box=821,1030,991,1119 size=700x366
2026-12-02 09:20:00 UTC  CROP  P20 P20_c01.jpg scan_box=588,1121,887,1216 size=700x222
2026-12-02 09:20:01 UTC  CROP  P21 P21_c01.jpg scan_box=1017,1093,1327,1292 size=700x449
2026-12-02 09:20:01 UTC  CROP  P22 P22_c01.jpg scan_box=715,1312,863,1378 size=700x312
2026-12-02 09:20:01 UTC  CROP  P23 P23_c01.jpg scan_box=1092,1289,1279,1397 size=700x404
2026-12-02 09:20:01 UTC  CROP  P24 P24_c01.jpg scan_box=1021,1439,1379,1691 size=700x493 on=page.jpg
2026-12-02 09:20:01 UTC  CROP  P25 P25_c01.jpg scan_box=862,1793,1173,1862 size=700x155
2026-12-02 09:20:01 UTC  CROP  P27 P27_c01.jpg scan_box=1536,1981,1685,2070 size=700x418
2026-12-02 09:20:01 UTC  CROP  P29 P29_c01.jpg scan_box=616,2104,823,2175 size=700x240
2026-12-02 09:20:02 UTC  CROP  P29 P29_c02.jpg scan_box=812,2102,1087,2182 size=700x204
2026-12-02 09:20:02 UTC  CROP  P30 P30_c01.jpg scan_box=355,2176,916,2220 size=700x55
2026-12-02 09:20:02 UTC  CROP  P31 P31_c01.jpg scan_box=1148,359,1699,572 size=700x271 on=G02
2026-12-02 09:20:02 UTC  CROP  P32 P32_c01.jpg scan_box=1220,799,1708,962 size=700x234 on=G04
2026-12-02 09:21:13 UTC  CROP  P32 P32_c02.jpg scan_box=1220,895,1710,980 size=700x121 on=G04
2026-12-02 09:21:13 UTC  CROP  P27 P27_c02.jpg scan_box=1543,65,1665,139 size=700x425 on=G01
2026-12-02 09:22:35 UTC  READINGS  places=17 letters=33 seen_sha256=610216a168a22f0b505a8856bf9122295bf2270088577bdb5233e65dc9bf1042
2026-12-02 09:23:56 UTC  CROP  X01 X01_c01.jpg scan_box=1393,1541,1714,1707 size=700x362 on=G06
2026-12-02 09:23:56 UTC  CROP  P29 P29_c03.jpg scan_box=758,2145,959,2201 size=700x195
2026-12-02 09:23:56 UTC  CROP  P32 P32_c03.jpg scan_box=1222,915,1599,981 size=700x123 on=G04
2026-12-02 09:26:32 UTC  APPLY  places=17 changed=6 page_sha256=dbc8ad0a0bd322c49e6a7e3f70c8d0ea7b9c57aba9ede0f0c87c6eaba0d3dfc7 answers_sha256=5a67dcd5d0a55b65ee9a8cc2ab07cb8d154cffd249613a307d9b0ab634449f86 unknown_commands=0
2026-12-02 09:26:32 UTC  DONE  all conditions hold
2026-12-02 09:48:23 UTC  APPLY  places=17 changed=6 page_sha256=dbc8ad0a0bd322c49e6a7e3f70c8d0ea7b9c57aba9ede0f0c87c6eaba0d3dfc7 answers_sha256=409c74b69b4c2fbb79d2a40c6b96202c7f9e4885e2f97b804a862634892c86e2 unknown_commands=0
2026-12-02 09:48:23 UTC  DONE  all conditions hold
2026-12-02 09:51:08 UTC  DONE  all conditions hold
```
