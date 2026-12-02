# How the run worked: Q23_07_23_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_07_23_058

Page: cote 23, scan 58. Written by tools/done.py from out/progress.log, 2026-12-02 13:49:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 7 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:26:32 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=14
2026-12-02 13:27:52 UTC  CROP  P01 P01_c01.jpg scan_box=875,384,944,428 size=700x446
2026-12-02 13:27:52 UTC  CROP  P03 P03_c01.jpg scan_box=1373,886,1438,948 size=700x668
2026-12-02 13:27:52 UTC  CROP  P04 P04_c01.jpg scan_box=1448,887,1512,952 size=689x700
2026-12-02 13:27:53 UTC  CROP  P06 P06_c01.jpg scan_box=484,1043,789,1113 size=700x161
2026-12-02 13:27:53 UTC  CROP  P07 P07_c01.jpg scan_box=1039,1354,1117,1420 size=700x592
2026-12-02 13:27:53 UTC  CROP  P08 P08_c01.jpg scan_box=724,1519,780,1576 size=688x700
2026-12-02 13:27:53 UTC  CROP  P10 P10_c01.jpg scan_box=713,2033,771,2085 size=700x628
2026-12-02 13:27:53 UTC  CROP  P11 P11_c01.jpg scan_box=445,2106,495,2166 size=583x700
2026-12-02 13:27:53 UTC  CROP  P12 P12_c01.jpg scan_box=663,2107,714,2171 size=558x700
2026-12-02 13:27:54 UTC  CROP  P13 P13_c01.jpg scan_box=1185,2108,1231,2165 size=565x700
2026-12-02 13:27:54 UTC  CROP  P14 P14_c01.jpg scan_box=1277,2105,1355,2169 size=700x574
2026-12-02 13:27:54 UTC  CROP  P15 P15_c01.jpg scan_box=123,1092,227,1264 size=423x700 on=page.jpg
2026-12-02 13:27:54 UTC  CROP  P18 P18_c01.jpg scan_box=39,1369,229,1504 size=700x497 on=G04
2026-12-02 13:29:54 UTC  READINGS  places=16 letters=29 seen_sha256=b3c936bc9baf30c2afd5dd16bc09dca0402afeb321786fa1fd7ad0e14c782251
2026-12-02 13:31:44 UTC  CROP  P15 P15_c02.jpg scan_box=15,7,327,128 size=700x271 on=page.jpg
2026-12-02 13:31:44 UTC  CROP  X01 X01_c01.jpg scan_box=1083,7,1215,96 size=700x472 on=page.jpg
2026-12-02 13:31:44 UTC  CROP  X02 X02_c01.jpg scan_box=625,1179,1291,1284 size=700x110 on=page.jpg
2026-12-02 13:31:44 UTC  CROP  X03 X03_c01.jpg scan_box=466,446,1103,722 size=700x303 on=page.jpg
2026-12-02 13:31:44 UTC  CROP  P24 P24_c01.jpg scan_box=151,2053,275,2212 size=546x700 on=page.jpg
2026-12-02 13:35:29 UTC  APPLY  places=16 changed=6 page_sha256=46f9b0439f2acf99b24858a7687bae78ae26492756b70ca5e0355fe071bc5e2f answers_sha256=6696475d394edc56aff24ecd89c52a92c369466da3ec6400773679931f0febc8 unknown_commands=0
2026-12-02 13:35:30 UTC  DONE  all conditions hold
2026-12-02 13:49:20 UTC  DONE  all conditions hold
```
