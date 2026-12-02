# How the run worked: P84_08_84_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_08_84_046

Page: cote 84, scan 46. Written by tools/done.py from out/progress.log, 2026-12-02 08:37:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 7 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 9 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:16:04 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=23
2026-12-02 08:18:10 UTC  CROP  P02 P02_c01.jpg scan_box=415,143,988,279 size=700x166
2026-12-02 08:18:11 UTC  CROP  P03 P03_c01.jpg scan_box=756,273,875,341 size=700x400
2026-12-02 08:18:11 UTC  CROP  P04 P04_c01.jpg scan_box=685,439,1136,567 size=700x199
2026-12-02 08:18:11 UTC  CROP  P04 P04_c02.jpg scan_box=1222,463,1667,563 size=700x157
2026-12-02 08:18:12 UTC  CROP  P05 P05_c01.jpg scan_box=1017,533,1443,617 size=700x138
2026-12-02 08:18:12 UTC  CROP  P07 P07_c01.jpg scan_box=1407,579,1661,636 size=700x157
2026-12-02 08:18:13 UTC  CROP  P07 P07_c02.jpg scan_box=149,680,519,752 size=700x136
2026-12-02 08:18:13 UTC  CROP  P10 P10_c01.jpg scan_box=579,751,675,812 size=700x445
2026-12-02 08:18:13 UTC  CROP  P13 P13_c01.jpg scan_box=1123,941,1444,1041 size=700x218
2026-12-02 08:18:14 UTC  CROP  P15 P15_c01.jpg scan_box=882,1184,1443,1287 size=700x129
2026-12-02 08:18:14 UTC  CROP  P15 P15_c02.jpg scan_box=935,1376,1461,1648 size=700x362
2026-12-02 08:18:15 UTC  CROP  P16 P16_c01.jpg scan_box=1225,1620,1655,1832 size=700x345
2026-12-02 08:18:15 UTC  CROP  P18 P18_c01.jpg scan_box=329,1833,619,1930 size=700x234
2026-12-02 08:18:15 UTC  CROP  P19 P19_c01.jpg scan_box=571,1852,961,1922 size=700x126
2026-12-02 08:18:16 UTC  CROP  P20 P20_c01.jpg scan_box=951,1856,1363,1924 size=700x116
2026-12-02 08:18:16 UTC  CROP  P21 P21_c01.jpg scan_box=429,2001,640,2073 size=700x239
2026-12-02 08:18:17 UTC  CROP  P24 P24_c01.jpg scan_box=43,1622,566,2113 size=700x657 on=page.jpg
2026-12-02 08:18:17 UTC  CROP  P24 P24_c02.jpg scan_box=390,1423,857,1925 size=651x700 on=page.jpg
2026-12-02 08:18:53 UTC  CROP  P24 P24_c03.jpg scan_box=11,1967,214,2196 size=621x700 on=M01
2026-12-02 08:20:05 UTC  READINGS  places=15 letters=30 seen_sha256=5e3c4e9be7d108ec674db59928cd039f3c2498f2ed156939ce226ea0cf761221
2026-12-02 08:23:34 UTC  CROP  X01 X01_c01.jpg scan_box=484,890,883,956 size=700x116 on=G02
2026-12-02 08:26:00 UTC  APPLY  places=15 changed=8 page_sha256=b0a28ce5529b2604a866ca4800b6bbe43474d21a1ef4ccf0ed7289cf1e3b4530 answers_sha256=b076aba921f27ff066e0c9b7317d0969f8c0d6666fcf3c7854a049b75020dfbc unknown_commands=0
2026-12-02 08:26:00 UTC  DONE  all conditions hold
2026-12-02 08:33:30 UTC  APPLY  places=15 changed=8 page_sha256=b0a28ce5529b2604a866ca4800b6bbe43474d21a1ef4ccf0ed7289cf1e3b4530 answers_sha256=2dde29dd05b519fc2b697889afa13130003a8496c0891ce50092c6ae904e6435 unknown_commands=0
2026-12-02 08:33:31 UTC  DONE  all conditions hold
2026-12-02 08:35:38 UTC  APPLY  places=15 changed=8 page_sha256=b0a28ce5529b2604a866ca4800b6bbe43474d21a1ef4ccf0ed7289cf1e3b4530 answers_sha256=2dde29dd05b519fc2b697889afa13130003a8496c0891ce50092c6ae904e6435 unknown_commands=0
2026-12-02 08:35:38 UTC  DONE  all conditions hold
2026-12-02 08:37:22 UTC  DONE  all conditions hold
```
