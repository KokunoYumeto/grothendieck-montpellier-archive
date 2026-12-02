# How the run worked: P70_07_70_094

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_07_70_094

Page: cote 70, scan 94. Written by tools/done.py from out/progress.log, 2026-12-02 08:17:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:43:09 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=21
2026-12-02 07:58:38 UTC  CROP  P01 P01_c01.jpg scan_box=1286,86,1505,162 size=700x243
2026-12-02 07:58:38 UTC  CROP  P02 P02_c01.jpg scan_box=724,201,907,294 size=700x356
2026-12-02 07:58:38 UTC  CROP  P02 P02_c02.jpg scan_box=1375,603,1505,673 size=700x377
2026-12-02 07:58:38 UTC  CROP  P02 P02_c03.jpg scan_box=1373,701,1502,764 size=700x342
2026-12-02 07:58:38 UTC  CROP  P03 P03_c01.jpg scan_box=1156,767,1673,909 size=700x192
2026-12-02 07:58:38 UTC  CROP  P03 P03_c02.jpg scan_box=864,890,1434,967 size=700x95
2026-12-02 07:58:38 UTC  CROP  P04 P04_c01.jpg scan_box=712,998,1091,1081 size=700x153
2026-12-02 07:58:39 UTC  CROP  P06 P06_c01.jpg scan_box=341,1093,1051,1164 size=700x70
2026-12-02 07:58:39 UTC  CROP  P07 P07_c01.jpg scan_box=784,1080,1226,1189 size=700x173
2026-12-02 07:58:39 UTC  CROP  P08 P08_c01.jpg scan_box=582,1269,785,1351 size=700x283
2026-12-02 07:58:39 UTC  CROP  P09 P09_c01.jpg scan_box=1209,1268,1353,1343 size=700x365
2026-12-02 07:58:39 UTC  CROP  P11 P11_c01.jpg scan_box=616,1437,778,1527 size=700x389
2026-12-02 07:58:39 UTC  CROP  P12 P12_c01.jpg scan_box=874,1721,1033,1796 size=700x330
2026-12-02 07:58:39 UTC  CROP  P13 P13_c01.jpg scan_box=526,1888,605,1964 size=700x673
2026-12-02 07:58:39 UTC  CROP  P16 P16_c01.jpg scan_box=386,2048,993,2160 size=700x129
2026-12-02 07:58:40 UTC  CROP  P17 P17_c01.jpg scan_box=1210,2009,1493,2119 size=700x272
2026-12-02 07:58:40 UTC  CROP  P18 P18_c01.jpg scan_box=1188,2154,1370,2216 size=700x238
2026-12-02 07:58:40 UTC  CROP  P19 P19_c01.jpg scan_box=576,2246,903,2306 size=700x128
2026-12-02 07:58:40 UTC  CROP  P20 P20_c01.jpg scan_box=1106,2225,1391,2309 size=700x206
2026-12-02 07:58:40 UTC  CROP  P21 P21_c01.jpg scan_box=812,2303,1238,2353 size=700x82
2026-12-02 07:58:40 UTC  CROP  P23 P23_c01.jpg scan_box=10,1195,332,1531 size=671x700 on=G03
2026-12-02 08:00:36 UTC  READINGS  places=19 letters=37 seen_sha256=a7c6d3233fa46754bff4c8b207c9afc9b8e3ebf011552cdeb5cdee5f05f05225
2026-12-02 08:06:35 UTC  APPLY  places=19 changed=13 page_sha256=48e6b0f4878126ffac83087366a92abe22c1265523e1f160f27e1ed6814facec answers_sha256=97b4669973141691467c2e2097b9a8d3418d5c2cfe71c5a1bf5c0e5b6ed5ac86 unknown_commands=0
2026-12-02 08:06:35 UTC  DONE-NOT-YET  2 missing
2026-12-02 08:07:30 UTC  APPLY  places=19 changed=13 page_sha256=48e6b0f4878126ffac83087366a92abe22c1265523e1f160f27e1ed6814facec answers_sha256=945b6cadf051a9f479682f140a2288c6bdd7541bdc6df06255f033727a7da986 unknown_commands=0
2026-12-02 08:07:30 UTC  DONE  all conditions hold
2026-12-02 08:15:12 UTC  APPLY  places=19 changed=13 page_sha256=48e6b0f4878126ffac83087366a92abe22c1265523e1f160f27e1ed6814facec answers_sha256=27db5300eb208b74278659fb8fd949c246d01c65f6283c4ba449c0c77688ffb3 unknown_commands=0
2026-12-02 08:15:13 UTC  DONE  all conditions hold
2026-12-02 08:17:35 UTC  DONE  all conditions hold
```
