# How the run worked: Q157x3_45_157-3_222

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_45_157-3_222

Page: cote 157-3, scan 222. Written by tools/done.py from out/progress.log, 2026-12-03 18:46:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:40:29 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=27
2026-12-03 18:41:52 UTC  CROP  P03 P03_c01.jpg scan_box=271,345,424,423 size=700x357
2026-12-03 18:41:52 UTC  CROP  P06 P06_c01.jpg scan_box=548,587,712,682 size=700x405
2026-12-03 18:41:53 UTC  CROP  P06 P06_c02.jpg scan_box=800,568,970,669 size=700x416
2026-12-03 18:41:53 UTC  CROP  P08 P08_c01.jpg scan_box=1011,741,1258,846 size=700x298
2026-12-03 18:41:53 UTC  CROP  P09 P09_c01.jpg scan_box=831,931,1072,1035 size=700x302
2026-12-03 18:41:53 UTC  CROP  P09 P09_c02.jpg scan_box=908,1014,1014,1089 size=700x495
2026-12-03 18:41:54 UTC  CROP  P11 P11_c01.jpg scan_box=933,1065,1157,1125 size=700x188
2026-12-03 18:41:54 UTC  CROP  P14 P14_c01.jpg scan_box=314,1436,586,1506 size=700x180
2026-12-03 18:41:54 UTC  CROP  P15 P15_c01.jpg scan_box=1179,1312,1461,1404 size=700x228
2026-12-03 18:41:54 UTC  CROP  P18 P18_c01.jpg scan_box=364,1747,569,1850 size=700x352
2026-12-03 18:41:54 UTC  CROP  P19 P19_c01.jpg scan_box=1291,1668,1645,1784 size=700x229
2026-12-03 18:41:54 UTC  CROP  P20 P20_c01.jpg scan_box=726,1773,1044,1848 size=700x165
2026-12-03 18:41:55 UTC  CROP  P25 P25_c01.jpg scan_box=1321,1930,1664,2005 size=700x153
2026-12-03 18:41:55 UTC  CROP  P26 P26_c01.jpg scan_box=558,2213,1053,2294 size=700x115
2026-12-03 18:41:55 UTC  CROP  P27 P27_c01.jpg scan_box=566,2278,1055,2353 size=700x107
2026-12-03 18:41:55 UTC  CROP  P28 P28_c01.jpg scan_box=15,1753,495,2341 size=571x700 on=G04
2026-12-03 18:42:31 UTC  CROP  P26 P26_c02.jpg scan_box=561,2119,1055,2219 size=700x142
2026-12-03 18:43:32 UTC  READINGS  places=14 letters=14 seen_sha256=cd90266a3d6fa2c488c0f2ad38de5cc2c50ee36a9c4f2a8cae42c1ba84f5732b
2026-12-03 18:46:32 UTC  APPLY  places=14 changed=5 page_sha256=0b23f769d2ac71b22123ff9017075868676c9267b367cc03f9f8942f4a3a0aa5 answers_sha256=b9fb5502e19ba9246ab5c05dbae6d7f8e56b431f51c3c8383e1526d7b3dc6735 unknown_commands=0
2026-12-03 18:46:32 UTC  DONE  all conditions hold
```
