# How the run worked: Q142s_03_142_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_03_142_019

Page: cote 142, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 15:49:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:45:03 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=17
2026-12-02 15:45:51 UTC  CROP  P02 P02_c01.jpg scan_box=413,445,564,533 size=700x408
2026-12-02 15:45:52 UTC  CROP  P06 P06_c01.jpg scan_box=1313,782,1556,928 size=700x421
2026-12-02 15:45:52 UTC  CROP  P08 P08_c01.jpg scan_box=1010,973,1102,1032 size=700x449
2026-12-02 15:45:52 UTC  CROP  P11 P11_c01.jpg scan_box=828,1193,1053,1275 size=700x255
2026-12-02 15:45:53 UTC  CROP  P12 P12_c01.jpg scan_box=1338,1114,1611,1234 size=700x308
2026-12-02 15:45:53 UTC  CROP  P13 P13_c01.jpg scan_box=862,1276,1083,1384 size=700x342
2026-12-02 15:45:54 UTC  CROP  P14 P14_c01.jpg scan_box=1286,1261,1358,1336 size=672x700
2026-12-02 15:45:54 UTC  CROP  P15 P15_c01.jpg scan_box=784,1398,1025,1510 size=700x325
2026-12-02 15:45:55 UTC  CROP  P16 P16_c01.jpg scan_box=177,1499,407,1630 size=700x399
2026-12-02 15:45:55 UTC  CROP  P17 P17_c01.jpg scan_box=214,2073,831,2210 size=700x155
2026-12-02 15:46:37 UTC  CROP  P15 P15_c02.jpg scan_box=726,1375,1026,1516 size=700x329 on=G03
2026-12-02 15:46:38 UTC  CROP  P12 P12_c02.jpg scan_box=159,1236,826,1405 size=700x177
2026-12-02 15:46:38 UTC  CROP  P16 P16_c02.jpg scan_box=1357,1354,1611,1438 size=700x231 on=G03
2026-12-02 15:47:33 UTC  READINGS  places=11 letters=15 seen_sha256=38357167560195aa6fac93eb81f0cc7ea4d680b24d701400096ae45ea2aa39bd
2026-12-02 15:49:05 UTC  APPLY  places=11 changed=7 page_sha256=032b88e97d8898bfc8ccc973931254acfb655be670f5140c3b4921e735d269bf answers_sha256=1a3074226e11e8121bb1e7abf9634d1b48168e039d3bc6057532b406e77c75c3 unknown_commands=0
2026-12-02 15:49:05 UTC  DONE  all conditions hold
```
