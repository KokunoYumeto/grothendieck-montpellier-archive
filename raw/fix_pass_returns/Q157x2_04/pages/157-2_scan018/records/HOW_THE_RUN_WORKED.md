# How the run worked: Q157x2_04_157-2_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_04_157-2_018

Page: cote 157-2, scan 18. Written by tools/done.py from out/progress.log, 2026-12-03 15:35:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:28:21 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=19
2026-12-03 15:29:43 UTC  CROP  P01 P01_c01.jpg scan_box=531,39,727,116 size=700x275
2026-12-03 15:29:43 UTC  CROP  P01 P01_c02.jpg scan_box=715,42,838,115 size=700x415
2026-12-03 15:29:43 UTC  CROP  P03 P03_c01.jpg scan_box=476,196,815,276 size=700x165
2026-12-03 15:29:43 UTC  CROP  P03 P03_c02.jpg scan_box=997,207,1190,296 size=700x323
2026-12-03 15:29:44 UTC  CROP  P04 P04_c01.jpg scan_box=981,280,1066,386 size=561x700
2026-12-03 15:29:44 UTC  CROP  P05 P05_c01.jpg scan_box=1051,265,1615,400 size=700x168
2026-12-03 15:29:44 UTC  CROP  P06 P06_c01.jpg scan_box=1107,383,1287,467 size=700x327
2026-12-03 15:29:44 UTC  CROP  X01 X01_c01.jpg scan_box=403,498,789,590 size=700x167 on=G02
2026-12-03 15:29:44 UTC  CROP  P09 P09_c01.jpg scan_box=695,934,801,1005 size=700x469
2026-12-03 15:29:45 UTC  CROP  P12 P12_c01.jpg scan_box=404,1680,516,1757 size=700x481
2026-12-03 15:29:45 UTC  CROP  P13 P13_c01.jpg scan_box=1156,1649,1237,1721 size=700x622
2026-12-03 15:29:45 UTC  CROP  P14 P14_c01.jpg scan_box=1378,1628,1517,1722 size=700x473
2026-12-03 15:29:46 UTC  CROP  P15 P15_c01.jpg scan_box=257,1767,436,1872 size=700x411
2026-12-03 15:29:46 UTC  CROP  P17 P17_c01.jpg scan_box=264,2024,716,2140 size=700x180
2026-12-03 15:29:46 UTC  CROP  P18 P18_c01.jpg scan_box=830,2100,927,2167 size=700x484
2026-12-03 15:29:46 UTC  CROP  P19 P19_c01.jpg scan_box=828,2183,988,2263 size=700x350
2026-12-03 15:29:47 UTC  CROP  P19 P19_c02.jpg scan_box=1015,2178,1204,2264 size=700x319
2026-12-03 15:31:49 UTC  READINGS  places=13 letters=13 seen_sha256=fcf7fc02ef093898007ae9050d3d64c4a5c43c2208bf6994b35d660461a62435
2026-12-03 15:32:31 UTC  CROP  X02 X02_c01.jpg scan_box=377,328,452,378 size=700x467 on=G02
2026-12-03 15:32:31 UTC  CROP  X03 X03_c01.jpg scan_box=495,652,1093,727 size=700x88 on=G03
2026-12-03 15:32:32 UTC  CROP  X04 X04_c01.jpg scan_box=255,979,429,1028 size=700x197 on=G03
2026-12-03 15:32:32 UTC  CROP  X05 X05_c01.jpg scan_box=563,1051,788,1114 size=700x196 on=G03
2026-12-03 15:32:32 UTC  CROP  X06 X06_c01.jpg scan_box=722,1329,855,1369 size=700x211 on=G04
2026-12-03 15:32:32 UTC  CROP  X07 X07_c01.jpg scan_box=438,1761,737,1838 size=700x180 on=G05
2026-12-03 15:34:39 UTC  APPLY  places=13 changed=21 page_sha256=4eaadc0c1a4b4b82b3cc9117d70123bb86ab6c7184e8ca45f39082bb08ddb921 answers_sha256=9fbf01ddee289dfffc46a46130cc993933414c575ee854e9863f059eea1640c6 unknown_commands=0
2026-12-03 15:34:39 UTC  DONE  all conditions hold
2026-12-03 15:35:08 UTC  APPLY  places=13 changed=21 page_sha256=c5deca82a75f4a9bd04cebb7b01832619cc361f96c6c1edb36d6fc07985f0e3a answers_sha256=9fbf01ddee289dfffc46a46130cc993933414c575ee854e9863f059eea1640c6 unknown_commands=0
2026-12-03 15:35:08 UTC  DONE  all conditions hold
```
