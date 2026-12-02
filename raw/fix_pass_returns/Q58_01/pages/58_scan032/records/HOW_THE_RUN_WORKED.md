# How the run worked: Q58_01_58_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q58_01_58_032

Page: cote 58, scan 32. Written by tools/done.py from out/progress.log, 2026-12-02 09:54:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:09:03 UTC  PLACES  places=14 pictures=1 his=0 placed_by_map=0
2026-12-02 09:10:08 UTC  CROP  P01 P01_c01.jpg scan_box=1185,87,1605,179 size=700x153 on=page.jpg
2026-12-02 09:10:08 UTC  CROP  P02 P02_c01.jpg scan_box=975,163,1185,248 size=700x283 on=page.jpg
2026-12-02 09:10:08 UTC  CROP  P03 P03_c01.jpg scan_box=240,274,431,366 size=700x337 on=page.jpg
2026-12-02 09:10:09 UTC  CROP  P04 P04_c01.jpg scan_box=304,289,968,419 size=700x137 on=page.jpg
2026-12-02 09:10:09 UTC  CROP  P05 P05_c01.jpg scan_box=609,422,1277,533 size=700x116 on=page.jpg
2026-12-02 09:10:09 UTC  CROP  P06 P06_c01.jpg scan_box=663,487,1330,606 size=700x125 on=page.jpg
2026-12-02 09:10:09 UTC  CROP  P07 P07_c01.jpg scan_box=411,655,701,751 size=700x232 on=page.jpg
2026-12-02 09:10:09 UTC  CROP  P08 P08_c01.jpg scan_box=30,609,347,854 size=700x541 on=page.jpg
2026-12-02 09:10:09 UTC  CROP  P10 P10_c01.jpg scan_box=930,720,1246,850 size=700x288 on=page.jpg
2026-12-02 09:10:09 UTC  CROP  P12 P12_c01.jpg scan_box=491,1059,892,1155 size=700x168 on=page.jpg
2026-12-02 09:10:10 UTC  CROP  P13 P13_c01.jpg scan_box=259,964,419,1120 size=700x682 on=page.jpg
2026-12-02 09:10:10 UTC  CROP  P15 P15_c01.jpg scan_box=263,1169,438,1318 size=700x596 on=page.jpg
2026-12-02 09:10:10 UTC  CROP  P16 P16_c01.jpg scan_box=725,1223,934,1298 size=700x251
2026-12-02 09:10:10 UTC  CROP  P17 P17_c01.jpg scan_box=30,590,347,865 size=700x607 on=page.jpg
2026-12-02 09:11:09 UTC  CROP  P06 P06_c02.jpg scan_box=1147,468,1540,602 size=700x239 on=page.jpg
2026-12-02 09:11:09 UTC  CROP  P08 P08_c02.jpg scan_box=0,575,332,865 size=700x611 on=page.jpg
2026-12-02 09:12:18 UTC  READINGS  places=14 letters=27 seen_sha256=7a97ec5752347c9e5c7bd8ef6d4cbcefece7e64a70e03adedb97ef36859cdba1
2026-12-02 09:14:57 UTC  CROP  X01 X01_c01.jpg scan_box=1181,1162,1570,1299 size=700x247 on=page.jpg
2026-12-02 09:16:26 UTC  APPLY  places=14 changed=7 page_sha256=4f310b1499fdc581b7fa04babfe13b5d48fafe35da2698d96f1f7847adce7b20 answers_sha256=d1b9181c548c71fe17e62d128836c0bb01f4f9ec74bbfb2f40640a274053dc3a unknown_commands=0
2026-12-02 09:16:26 UTC  DONE  all conditions hold
2026-12-02 09:51:19 UTC  APPLY  places=14 changed=7 page_sha256=063552d94c92a01d94b82edd1ca3badc3d162767168b017bbc762d1fd64f9337 answers_sha256=150df033c3079faeafc3bd9559d1a5c7bfbb8dbc9f499fe7dc0d3c0469582c94 unknown_commands=0
2026-12-02 09:51:19 UTC  DONE  all conditions hold
2026-12-02 09:54:07 UTC  DONE  all conditions hold
```
