# How the run worked: Q64_02_64_135

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_02_64_135

Page: cote 64, scan 135. Written by tools/done.py from out/progress.log, 2026-12-02 12:04:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:56:30 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=15
2026-12-02 11:58:06 UTC  CROP  P07 P07_c01.jpg scan_box=1359,1408,1471,1491 size=700x519
2026-12-02 11:58:07 UTC  CROP  P09 P09_c01.jpg scan_box=1166,1498,1466,1609 size=700x259
2026-12-02 11:58:07 UTC  CROP  P10 P10_c01.jpg scan_box=914,1639,1010,1694 size=700x401
2026-12-02 11:58:07 UTC  CROP  P11 P11_c01.jpg scan_box=587,1715,721,1819 size=700x543
2026-12-02 11:58:07 UTC  CROP  P12 P12_c01.jpg scan_box=879,1821,1008,1886 size=700x353
2026-12-02 11:58:08 UTC  CROP  P13 P13_c01.jpg scan_box=1232,1802,1482,1888 size=700x241
2026-12-02 11:58:08 UTC  CROP  P14 P14_c01.jpg scan_box=326,1886,482,1940 size=700x242
2026-12-02 11:58:08 UTC  CROP  P17 P17_c01.jpg scan_box=28,1508,286,1674 size=700x450 on=G04
2026-12-02 11:58:08 UTC  CROP  P17 P17_c02.jpg scan_box=96,1529,258,1599 size=700x302 on=G04
2026-12-02 11:58:08 UTC  CROP  P18 P18_c01.jpg scan_box=50,767,272,1112 size=450x700 on=G02
2026-12-02 11:58:09 UTC  CROP  P03 P03_c01.jpg scan_box=876,303,1001,374 size=700x398 on=G01
2026-12-02 11:58:09 UTC  CROP  X01 X01_c01.jpg scan_box=946,1930,1093,2004 size=700x352 on=G05
2026-12-02 11:59:35 UTC  CROP  P06 P06_c01.jpg scan_box=1088,1195,1506,1307 size=700x188
2026-12-02 11:59:35 UTC  READINGS  places=10 letters=19 seen_sha256=d07e1e706d6d4000568251b99ad4f439701df270820eb635f73f7f0e12dac999
2026-12-02 12:02:49 UTC  APPLY  places=10 changed=3 page_sha256=bc62bb453d536b284abe30887fb4e132336b0b285a02345026c726cdecb7fa8d answers_sha256=a2ff94243cbc2ee53864369f541000a73b91c60049f1ece9311e55ec2f638d6b unknown_commands=0
2026-12-02 12:02:49 UTC  DONE  all conditions hold
2026-12-02 12:04:20 UTC  DONE  all conditions hold
```
