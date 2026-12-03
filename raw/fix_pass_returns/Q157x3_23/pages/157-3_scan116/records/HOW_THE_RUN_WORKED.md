# How the run worked: Q157x3_23_157-3_116

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_23_157-3_116

Page: cote 157-3, scan 116. Written by tools/done.py from out/progress.log, 2026-12-03 17:18:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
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
2026-12-03 17:11:28 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=23
2026-12-03 17:12:35 UTC  CROP  P01 P01_c01.jpg scan_box=311,104,532,167 size=700x200
2026-12-03 17:12:35 UTC  CROP  P02 P02_c01.jpg scan_box=1128,238,1255,307 size=700x380
2026-12-03 17:12:35 UTC  CROP  P06 P06_c01.jpg scan_box=1272,652,1453,714 size=700x240
2026-12-03 17:12:36 UTC  CROP  P07 P07_c01.jpg scan_box=1505,658,1647,729 size=700x350
2026-12-03 17:12:36 UTC  CROP  P08 P08_c01.jpg scan_box=495,879,779,995 size=700x286
2026-12-03 17:12:36 UTC  CROP  P10 P10_c01.jpg scan_box=577,1092,667,1163 size=700x552
2026-12-03 17:12:36 UTC  CROP  P11 P11_c01.jpg scan_box=993,1068,1341,1151 size=700x167
2026-12-03 17:12:36 UTC  CROP  P16 P16_c01.jpg scan_box=1170,1329,1264,1404 size=700x559
2026-12-03 17:12:37 UTC  CROP  P18 P18_c01.jpg scan_box=577,1446,694,1523 size=700x461
2026-12-03 17:12:37 UTC  CROP  P19 P19_c01.jpg scan_box=786,1502,957,1576 size=700x303
2026-12-03 17:12:37 UTC  CROP  P20 P20_c01.jpg scan_box=719,1565,947,1705 size=700x430
2026-12-03 17:12:37 UTC  CROP  P20 P20_c02.jpg scan_box=621,1707,722,1768 size=700x423
2026-12-03 17:12:38 UTC  CROP  P20 P20_c03.jpg scan_box=1193,1649,1270,1728 size=682x700
2026-12-03 17:12:38 UTC  CROP  P23 P23_c01.jpg scan_box=1122,2148,1217,2243 size=700x700
2026-12-03 17:13:55 UTC  READINGS  places=12 letters=12 seen_sha256=39a5221c8c54f486e609008b15e2a5e0aea2f61adefd4eb9bd3afb9f566d9b28
2026-12-03 17:15:31 UTC  CROP  P19 P19_c02.jpg scan_box=896,1508,950,1564 size=675x700
2026-12-03 17:17:10 UTC  APPLY  places=12 changed=9 page_sha256=ecbd717d3e6bf239194c1ec59e4035ea16499c6a3505b5a17518cc5f87bb3bf6 answers_sha256=772ab5d4411d0b86b37a5c312bae4d98d118b645e010f6e851e874a1ac270974 unknown_commands=1
2026-12-03 17:17:10 UTC  DONE  all conditions hold
2026-12-03 17:17:29 UTC  APPLY  places=12 changed=9 page_sha256=7533a913849f7b6f9965c305f62aca4ccf9f9311de4ca5c425e4cbb26d842d54 answers_sha256=1e4d80a5297a4375f10024f9ec4217f1242230ee37f58a426a01c84a504b977a unknown_commands=0
2026-12-03 17:17:29 UTC  DONE  all conditions hold
2026-12-03 17:18:01 UTC  DONE  all conditions hold
```
