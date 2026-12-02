# How the run worked: Q149s_02_149_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_02_149_030

Page: cote 149, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 15:45:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:40:32 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=26
2026-12-02 15:41:38 UTC  CROP  P02 P02_c01.jpg scan_box=650,222,871,334 size=700x355
2026-12-02 15:41:39 UTC  CROP  P03 P03_c01.jpg scan_box=398,385,534,467 size=700x422
2026-12-02 15:41:39 UTC  CROP  P04 P04_c01.jpg scan_box=545,408,1260,548 size=700x137
2026-12-02 15:41:39 UTC  CROP  P11 P11_c01.jpg scan_box=602,813,700,898 size=700x607
2026-12-02 15:41:39 UTC  CROP  P14 P14_c01.jpg scan_box=1386,864,1661,991 size=700x323
2026-12-02 15:41:39 UTC  CROP  P15 P15_c01.jpg scan_box=1392,1003,1664,1127 size=700x319
2026-12-02 15:41:40 UTC  CROP  P16 P16_c01.jpg scan_box=1065,1158,1212,1256 size=700x467
2026-12-02 15:41:40 UTC  CROP  P17 P17_c01.jpg scan_box=1265,1153,1414,1250 size=700x456
2026-12-02 15:41:40 UTC  CROP  P18 P18_c01.jpg scan_box=1332,1273,1499,1378 size=700x440
2026-12-02 15:41:41 UTC  CROP  P19 P19_c01.jpg scan_box=843,1705,1044,1796 size=700x317
2026-12-02 15:41:41 UTC  CROP  P26 P26_c01.jpg scan_box=1111,2254,1348,2315 size=700x180
2026-12-02 15:41:41 UTC  CROP  P27 P27_c01.jpg scan_box=15,1746,383,2089 size=700x652
2026-12-02 15:41:41 UTC  CROP  P29 P29_c01.jpg scan_box=15,2280,88,2356 size=672x700
2026-12-02 15:41:42 UTC  CROP  X01 X01_c01.jpg scan_box=1148,771,1462,890 size=700x265 on=G02
2026-12-02 15:41:42 UTC  CROP  X02 X02_c01.jpg scan_box=771,1049,982,1139 size=700x299 on=G03
2026-12-02 15:42:44 UTC  READINGS  places=13 letters=18 seen_sha256=dce8601795b2ebd0c591d06eb26757662020d6e19d184e6d04aa9c6795708ca1
2026-12-02 15:44:12 UTC  CROP  X03 X03_c01.jpg scan_box=970,1584,1064,1650 size=700x491 on=G04
2026-12-02 15:45:59 UTC  APPLY  places=13 changed=9 page_sha256=136cf3b5d72fa01884506f6e47763df313aaef729c853a22f4ff2642a4f20729 answers_sha256=e43e0ec5f7d9ea2aae04ad44dd60ee1fd1f049094da99d3091c8dddd4d5a9792 unknown_commands=0
2026-12-02 15:45:59 UTC  DONE  all conditions hold
```
