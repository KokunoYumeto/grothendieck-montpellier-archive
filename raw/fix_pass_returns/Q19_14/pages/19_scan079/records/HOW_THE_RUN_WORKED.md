# How the run worked: Q19_14_19_079

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_14_19_079

Page: cote 19, scan 79. Written by tools/done.py from out/progress.log, 2026-12-02 09:33:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 12 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 25 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 12 |
| kept, without a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:00:55 UTC  PLACES  places=32 pictures=5 his=0 placed_by_map=31
2026-12-02 09:03:22 UTC  CROP  P01 P01_c01.jpg scan_box=689,77,763,156 size=656x700
2026-12-02 09:03:22 UTC  CROP  P02 P02_c01.jpg scan_box=1514,75,1573,144 size=599x700
2026-12-02 09:03:22 UTC  CROP  P03 P03_c01.jpg scan_box=727,128,1011,179 size=700x126
2026-12-02 09:03:22 UTC  CROP  P04 P04_c01.jpg scan_box=1329,120,1543,167 size=700x154
2026-12-02 09:03:23 UTC  CROP  P05 P05_c01.jpg scan_box=1061,121,1670,234 size=700x130
2026-12-02 09:03:23 UTC  CROP  P06 P06_c01.jpg scan_box=686,170,762,259 size=598x700
2026-12-02 09:03:23 UTC  CROP  P07 P07_c01.jpg scan_box=1146,171,1338,246 size=700x273
2026-12-02 09:03:23 UTC  CROP  P10 P10_c01.jpg scan_box=210,382,371,467 size=700x370
2026-12-02 09:03:23 UTC  CROP  P12 P12_c01.jpg scan_box=201,474,287,566 size=654x700
2026-12-02 09:03:23 UTC  CROP  P13 P13_c01.jpg scan_box=734,437,857,540 size=700x586
2026-12-02 09:03:24 UTC  CROP  P15 P15_c01.jpg scan_box=628,638,852,708 size=700x219
2026-12-02 09:03:24 UTC  CROP  P16 P16_c01.jpg scan_box=748,754,1153,885 size=700x226
2026-12-02 09:03:24 UTC  CROP  P17 P17_c01.jpg scan_box=545,1117,940,1195 size=700x138 on=G04
2026-12-02 09:03:24 UTC  CROP  P18 P18_c01.jpg scan_box=1192,1114,1356,1183 size=700x295 on=G04
2026-12-02 09:03:24 UTC  CROP  P19 P19_c01.jpg scan_box=272,1241,445,1298 size=700x231 on=G04
2026-12-02 09:03:24 UTC  CROP  P20 P20_c01.jpg scan_box=960,1162,1482,1290 size=700x172 on=G04
2026-12-02 09:03:24 UTC  CROP  P20 P20_c02.jpg scan_box=1181,1224,1357,1286 size=700x247 on=G04
2026-12-02 09:03:25 UTC  CROP  P21 P21_c01.jpg scan_box=300,1260,856,1333 size=700x92
2026-12-02 09:03:25 UTC  CROP  P21 P21_c02.jpg scan_box=805,1253,1137,1327 size=700x156
2026-12-02 09:03:25 UTC  CROP  P22 P22_c01.jpg scan_box=334,1306,779,1363 size=700x90
2026-12-02 09:03:25 UTC  CROP  P22 P22_c02.jpg scan_box=751,1296,1162,1353 size=700x97
2026-12-02 09:03:25 UTC  CROP  P23 P23_c01.jpg scan_box=1281,1330,1640,1397 size=700x131
2026-12-02 09:03:26 UTC  CROP  P31 P31_c01.jpg scan_box=1011,1932,1365,2096 size=700x324
2026-12-02 09:03:26 UTC  CROP  P37 P37_c01.jpg scan_box=1394,1215,1674,1543 size=598x700 on=G04
2026-12-02 09:06:11 UTC  READINGS  places=32 letters=64 seen_sha256=912055f1599951394cd6d6d6f33c8e473b17cb5ff5a9371c1f1e6492d9add54b
2026-12-02 09:07:59 UTC  CROP  P22 P22_c03.jpg scan_box=756,1301,871,1347 size=700x280
2026-12-02 09:07:59 UTC  CROP  P34 P34_c01.jpg scan_box=1442,1230,1665,1360 size=700x408 on=G04
2026-12-02 09:07:59 UTC  CROP  X01 X01_c01.jpg scan_box=1520,155,1670,236 size=700x378 on=G01
2026-12-02 09:07:59 UTC  CROP  X02 X02_c01.jpg scan_box=943,1122,1128,1191 size=700x261 on=G04
2026-12-02 09:10:32 UTC  APPLY  places=32 changed=10 page_sha256=742b8bdb1965725d55cc03f0229640f8ebb1f961d27c365d27b70629d1b71e39 answers_sha256=2c3c87ca6e02c95bfa3acb28084cf50ecbea2afbfa71db830f7af26e984068f8 unknown_commands=1
2026-12-02 09:10:32 UTC  DONE  all conditions hold
2026-12-02 09:11:22 UTC  APPLY  places=32 changed=10 page_sha256=0d8950beadf81495c095ccd9908ec1cf09ba214f75f086bfbbfa290f0c92822f answers_sha256=8d667986bed8319cf763f513fdf6e01e11244f232349c19b206c68504ebcafc8 unknown_commands=0
2026-12-02 09:11:22 UTC  DONE  all conditions hold
2026-12-02 09:30:33 UTC  APPLY  places=32 changed=10 page_sha256=0d8950beadf81495c095ccd9908ec1cf09ba214f75f086bfbbfa290f0c92822f answers_sha256=94c11023a55df6599a2066cd8d000cff2985337b82194b930e09cf2783a3317d unknown_commands=0
2026-12-02 09:30:33 UTC  DONE  all conditions hold
2026-12-02 09:33:10 UTC  DONE  all conditions hold
```
