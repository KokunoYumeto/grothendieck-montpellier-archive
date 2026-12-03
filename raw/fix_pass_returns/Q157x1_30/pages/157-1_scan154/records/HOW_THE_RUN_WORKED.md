# How the run worked: Q157x1_30_157-1_154

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_30_157-1_154

Page: cote 157-1, scan 154. Written by tools/done.py from out/progress.log, 2026-12-03 15:29:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 1 |

## Places

21 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 18 |

| decided by | places |
|---|---|
| INK | 12 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 3 |
| low | 6 |
| medium | 12 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| changed, without a close-up | 1 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: P05 (none (G01 x0.84)).

## The log

```
2026-12-03 15:17:48 UTC  PLACES  places=21 pictures=7 his=0 placed_by_map=28
2026-12-03 15:20:42 UTC  CROP  P03 P03_c01.jpg scan_box=747,170,913,264 size=700x396
2026-12-03 15:20:42 UTC  CROP  P04 P04_c01.jpg scan_box=232,210,771,337 size=700x165
2026-12-03 15:20:42 UTC  CROP  P04 P04_c02.jpg scan_box=828,209,1545,292 size=700x81
2026-12-03 15:20:42 UTC  CROP  P06 P06_c01.jpg scan_box=334,456,436,541 size=700x583
2026-12-03 15:20:42 UTC  CROP  P09 P09_c01.jpg scan_box=263,825,397,915 size=700x470
2026-12-03 15:20:43 UTC  CROP  P10 P10_c01.jpg scan_box=1376,680,1491,771 size=700x554
2026-12-03 15:20:43 UTC  CROP  P12 P12_c01.jpg scan_box=384,1055,556,1144 size=700x362
2026-12-03 15:20:43 UTC  CROP  P14 P14_c01.jpg scan_box=536,1231,734,1347 size=700x410 on=G04
2026-12-03 15:20:43 UTC  CROP  P15 P15_c01.jpg scan_box=1192,1139,1642,1272 size=700x207
2026-12-03 15:20:44 UTC  CROP  P17 P17_c01.jpg scan_box=217,1476,625,1596 size=700x206 on=M01
2026-12-03 15:20:44 UTC  CROP  P18 P18_c01.jpg scan_box=356,1564,985,1680 size=700x129 on=M01
2026-12-03 15:20:44 UTC  CROP  P22 P22_c01.jpg scan_box=500,1639,1115,1815 size=700x200
2026-12-03 15:20:44 UTC  CROP  P22 P22_c02.jpg scan_box=1073,1563,1664,1763 size=700x237
2026-12-03 15:20:44 UTC  CROP  P23 P23_c01.jpg scan_box=530,1768,1043,1868 size=700x136
2026-12-03 15:20:45 UTC  CROP  P24 P24_c01.jpg scan_box=861,1791,1117,1885 size=700x257
2026-12-03 15:20:45 UTC  CROP  P25 P25_c01.jpg scan_box=229,1954,622,2151 size=700x351 on=M01
2026-12-03 15:20:45 UTC  CROP  P26 P26_c01.jpg scan_box=1342,2046,1499,2146 size=700x446
2026-12-03 15:20:45 UTC  CROP  P27 P27_c01.jpg scan_box=1015,2168,1162,2258 size=700x429
2026-12-03 15:20:46 UTC  CROP  P29 P29_c01.jpg scan_box=187,326,603,690 size=700x612 on=page.jpg
2026-12-03 15:20:46 UTC  CROP  P29 P29_c02.jpg scan_box=3,605,375,1072 size=558x700 on=page.jpg
2026-12-03 15:20:46 UTC  CROP  P31 P31_c01.jpg scan_box=5,1431,392,1884 size=598x700 on=M01
2026-12-03 15:20:46 UTC  CROP  P31 P31_c02.jpg scan_box=5,1703,398,2088 size=700x686 on=M01
2026-12-03 15:20:47 UTC  CROP  P32 P32_c01.jpg scan_box=0,1801,483,2205 size=700x586 on=page.jpg
2026-12-03 15:23:53 UTC  READINGS  places=21 letters=21 seen_sha256=3166b4c60f20481b7256fa300672513857c6553f11dbec6fb5aac94bbc095bed
2026-12-03 15:26:06 UTC  CROP  X01 X01_c01.jpg scan_box=852,1774,1234,1922 size=700x271 on=G05
2026-12-03 15:28:50 UTC  APPLY  places=21 changed=13 page_sha256=756dcc838d498d87d1d2fa2bbdadce5d3685c8ac7062c44f0de2348a3ca6cdc6 answers_sha256=f34ea005b154e6fd96acf16dddebebacfd55376a53529e2c1eddd1e9f4bcddd0 unknown_commands=0
2026-12-03 15:28:50 UTC  DONE-NOT-YET  1 missing
2026-12-03 15:29:10 UTC  CROP-REFUSED  P28 used=24 cap=23
2026-12-03 15:29:53 UTC  APPLY  places=21 changed=12 page_sha256=9031ee4c7fa14dd85400ae67a502da981e8cb84d8393eec470f80601a53ce0e2 answers_sha256=b0f6286aafed1ab41028066a92e8fbdcbff9a3ad695e3396c2d6dba2def8d030 unknown_commands=0
2026-12-03 15:29:53 UTC  DONE  all conditions hold
```
