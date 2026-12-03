# How the run worked: Q157x5_90_157-5_451

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_90_157-5_451

Page: cote 157-5, scan 451. Written by tools/done.py from out/progress.log, 2026-12-03 15:25:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 6 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:17:30 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=21
2026-12-03 15:18:48 UTC  CROP  P04 P04_c01.jpg scan_box=1159,351,1281,451 size=700x574
2026-12-03 15:18:48 UTC  CROP  P05 P05_c01.jpg scan_box=980,430,1552,618 size=700x230
2026-12-03 15:18:49 UTC  CROP  P06 P06_c01.jpg scan_box=250,728,996,920 size=700x180
2026-12-03 15:18:49 UTC  CROP  P08 P08_c01.jpg scan_box=11,886,459,1225 size=700x530 on=page.jpg
2026-12-03 15:18:49 UTC  CROP  P09 P09_c01.jpg scan_box=315,878,469,1085 size=521x700
2026-12-03 15:18:49 UTC  CROP  P10 P10_c01.jpg scan_box=853,888,1616,1076 size=700x172
2026-12-03 15:18:49 UTC  CROP  P11 P11_c01.jpg scan_box=583,1034,734,1174 size=700x649 on=G02
2026-12-03 15:18:50 UTC  CROP  P12 P12_c01.jpg scan_box=1457,1013,1609,1123 size=700x507
2026-12-03 15:18:50 UTC  CROP  P14 P14_c01.jpg scan_box=763,1267,1223,1383 size=700x177
2026-12-03 15:18:50 UTC  CROP  P17 P17_c01.jpg scan_box=1187,1579,1325,1672 size=700x472
2026-12-03 15:18:50 UTC  CROP  P18 P18_c01.jpg scan_box=240,1831,390,1963 size=700x616
2026-12-03 15:18:50 UTC  CROP  P19 P19_c01.jpg scan_box=1472,1885,1636,2012 size=700x542
2026-12-03 15:18:51 UTC  CROP  P20 P20_c01.jpg scan_box=707,2205,808,2295 size=700x624
2026-12-03 15:18:51 UTC  CROP  P22 P22_c01.jpg scan_box=3,1253,491,1808 size=615x700 on=page.jpg
2026-12-03 15:19:54 UTC  CROP  P22 P22_c02.jpg scan_box=103,1097,603,1525 size=700x599 on=page.jpg
2026-12-03 15:20:19 UTC  CROP  P08 P08_c02.jpg scan_box=183,790,555,1050 size=700x489 on=page.jpg
2026-12-03 15:21:52 UTC  READINGS  places=14 letters=14 seen_sha256=f0561b44f2a4a3446daea0eb07314c42c4b97d054231d609be103603eaacc8d7
2026-12-03 15:25:32 UTC  APPLY  places=14 changed=8 page_sha256=7714f52a2fe15d216a66b597bc728d765e0e6f51504fae6f36a9a5159264d5e4 answers_sha256=96540834cbf92b58b39e231e9a5d488491b873b426eb4f509cb86012524d8f9c unknown_commands=0
2026-12-03 15:25:32 UTC  DONE  all conditions hold
```
