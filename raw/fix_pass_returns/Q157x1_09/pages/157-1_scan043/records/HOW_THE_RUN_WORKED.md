# How the run worked: Q157x1_09_157-1_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_09_157-1_043

Page: cote 157-1, scan 43. Written by tools/done.py from out/progress.log, 2026-12-03 20:35:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:16:26 UTC  PLACES  places=10 pictures=8 his=0 placed_by_map=19
2026-12-03 20:17:18 UTC  CROP  P03 P03_c01.jpg scan_box=734,153,932,304 size=700x534
2026-12-03 20:17:19 UTC  CROP  P03 P03_c02.jpg scan_box=1168,279,1667,389 size=700x154
2026-12-03 20:17:19 UTC  CROP  P04 P04_c01.jpg scan_box=361,252,460,333 size=700x573
2026-12-03 20:17:20 UTC  CROP  P05 P05_c01.jpg scan_box=537,350,854,597 size=700x545
2026-12-03 20:17:20 UTC  CROP  P07 P07_c01.jpg scan_box=406,1128,491,1179 size=700x420
2026-12-03 20:17:21 UTC  CROP  P11 P11_c01.jpg scan_box=246,1416,603,1513 size=700x190 on=M02
2026-12-03 20:17:22 UTC  CROP  P17 P17_c01.jpg scan_box=440,2224,745,2277 size=700x122 on=G05
2026-12-03 20:17:22 UTC  CROP  P18 P18_c01.jpg scan_box=777,2189,1221,2326 size=700x216
2026-12-03 20:17:23 UTC  CROP  P19 P19_c01.jpg scan_box=1088,2255,1252,2328 size=700x312
2026-12-03 20:17:23 UTC  CROP  P22 P22_c01.jpg scan_box=64,2003,407,2178 size=700x357 on=G04
2026-12-03 20:17:23 UTC  CROP  P23 P23_c01.jpg scan_box=1332,1949,1615,2222 size=700x675
2026-12-03 20:17:24 UTC  CROP  P23 P23_c02.jpg scan_box=1338,2178,1658,2339 size=700x352
2026-12-03 20:17:24 UTC  CROP  P23 P23_c03.jpg scan_box=1410,2118,1658,2334 size=700x610 on=page.jpg
2026-12-03 20:18:52 UTC  READINGS  places=10 letters=10 seen_sha256=42a00cba0b8591c5281597cce2bb7f5bb69eaedd094e7928caf7b3ab1a8a9ebf
2026-12-03 20:20:40 UTC  CROP  X01 X01_c01.jpg scan_box=1322,1617,1557,1709 size=700x274 on=G04
2026-12-03 20:20:41 UTC  CROP  P15 P15_c01.jpg scan_box=1243,1718,1372,1811 size=700x505 on=G04
2026-12-03 20:20:41 UTC  CROP  X02 X02_c01.jpg scan_box=150,1352,512,1434 size=700x159 on=M02
2026-12-03 20:22:17 UTC  APPLY  places=10 changed=11 page_sha256=f4bcb8c4578b77bb262806e4e0ef24c4eb66ff10773b423bfba527e9bb53d6e9 answers_sha256=344a8db299425bcce83949f10534193d7a16cd9790276a03cae36080663c5f98 unknown_commands=1
2026-12-03 20:22:18 UTC  DONE  all conditions hold
2026-12-03 20:34:18 UTC  APPLY  places=10 changed=11 page_sha256=f4bcb8c4578b77bb262806e4e0ef24c4eb66ff10773b423bfba527e9bb53d6e9 answers_sha256=d3bc0ccab9dce280e2204034fae7ca1670b183f2ddef3bed128f340b54ed1fbf unknown_commands=1
2026-12-03 20:34:18 UTC  DONE  all conditions hold
2026-12-03 20:35:21 UTC  DONE  all conditions hold
```
