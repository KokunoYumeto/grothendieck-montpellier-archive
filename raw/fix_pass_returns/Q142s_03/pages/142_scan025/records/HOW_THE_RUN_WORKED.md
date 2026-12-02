# How the run worked: Q142s_03_142_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_03_142_025

Page: cote 142, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 16:36:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 5 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 6.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:58:20 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=26
2026-12-02 16:00:24 UTC  CROP  P03 P03_c01.jpg scan_box=257,138,838,219 size=700x98
2026-12-02 16:00:24 UTC  CROP  P04 P04_c01.jpg scan_box=502,175,831,256 size=700x172
2026-12-02 16:00:24 UTC  CROP  P09 P09_c01.jpg scan_box=1372,239,1602,331 size=700x280
2026-12-02 16:00:25 UTC  CROP  P10 P10_c01.jpg scan_box=839,345,1231,426 size=700x145
2026-12-02 16:00:25 UTC  CROP  P13 P13_c01.jpg scan_box=674,570,881,699 size=700x436 on=G01
2026-12-02 16:00:26 UTC  CROP  P14 P14_c01.jpg scan_box=386,695,1064,843 size=700x153
2026-12-02 16:00:26 UTC  CROP  P15 P15_c01.jpg scan_box=448,813,957,980 size=700x230
2026-12-02 16:00:27 UTC  CROP  P16 P16_c01.jpg scan_box=364,962,1073,1219 size=700x254
2026-12-02 16:00:27 UTC  CROP  P17 P17_c01.jpg scan_box=373,1204,471,1292 size=700x629
2026-12-02 16:00:27 UTC  CROP  P18 P18_c01.jpg scan_box=362,1293,749,1434 size=700x255 on=G03
2026-12-02 16:00:28 UTC  CROP  P18 P18_c02.jpg scan_box=704,1267,1412,1434 size=700x165 on=G03
2026-12-02 16:01:53 UTC  CROP  P18 P18_c03.jpg scan_box=931,1278,1050,1406 size=651x700 on=G03
2026-12-02 16:01:53 UTC  CROP  P19 P19_c01.jpg scan_box=948,1390,1464,1500 size=700x149 on=G03
2026-12-02 16:01:54 UTC  CROP  P20 P20_c01.jpg scan_box=198,1558,725,1898 size=700x452
2026-12-02 16:01:54 UTC  CROP  P20 P20_c02.jpg scan_box=765,1576,1243,1719 size=700x209
2026-12-02 16:01:55 UTC  CROP  P26 P26_c01.jpg scan_box=344,2260,837,2347 size=700x124
2026-12-02 16:01:55 UTC  CROP  P28 P28_c01.jpg scan_box=11,18,538,468 size=700x598 on=G01
2026-12-02 16:01:56 UTC  CROP  P28 P28_c02.jpg scan_box=5,352,549,833 size=700x619 on=G01
2026-12-02 16:01:56 UTC  CROP  P31 P31_c01.jpg scan_box=3,1765,500,2310 size=638x700 on=G03
2026-12-02 16:01:56 UTC  CROP  P31 P31_c02.jpg scan_box=0,2025,315,2344 size=691x700 on=G04
2026-12-02 16:03:16 UTC  CROP  P20 P20_c03.jpg scan_box=1265,1552,1661,1688 size=700x240
2026-12-02 16:03:16 UTC  CROP  P16 P16_c02.jpg scan_box=657,1039,935,1135 size=700x242
2026-12-02 16:23:56 UTC  READINGS  places=16 letters=20 seen_sha256=66603b68540a489ab3d11c914eafc20aee6ca451e8bf6cfc6ddb3ca5d24cc912
2026-12-02 16:28:12 UTC  CROP  X01 X01_c01.jpg scan_box=603,2193,839,2281 size=700x261 on=G04
2026-12-02 16:28:12 UTC  CROP  P21 P21_c01.jpg scan_box=1233,1757,1467,1943 size=700x556 on=G03
2026-12-02 16:29:49 UTC  CROP  P02 P02_c01.jpg scan_box=943,71,1106,158 size=700x374 on=G01
2026-12-02 16:34:05 UTC  APPLY  places=16 changed=15 page_sha256=83883d907a3af85a83534d4088880dd47e3581785768d8e84f2708239812d1f5 answers_sha256=c03408f0a53a26b4637d7b111083da80f8c283fcbc7064a0155844e10b4ebfb4 unknown_commands=0
2026-12-02 16:34:05 UTC  DONE  all conditions hold
2026-12-02 16:36:53 UTC  DONE  all conditions hold
```
