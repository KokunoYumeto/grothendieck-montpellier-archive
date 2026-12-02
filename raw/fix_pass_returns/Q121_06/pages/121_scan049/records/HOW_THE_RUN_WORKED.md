# How the run worked: Q121_06_121_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_06_121_049

Page: cote 121, scan 49. Written by tools/done.py from out/progress.log, 2026-12-02 09:39:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 7 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:59:25 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=21
2026-12-02 09:00:58 UTC  CROP  P01 P01_c01.jpg scan_box=234,40,436,110 size=700x243
2026-12-02 09:00:58 UTC  CROP  P04 P04_c01.jpg scan_box=879,359,1138,450 size=700x246
2026-12-02 09:00:58 UTC  CROP  P05 P05_c01.jpg scan_box=1193,373,1472,460 size=700x218
2026-12-02 09:00:58 UTC  CROP  P07 P07_c01.jpg scan_box=247,593,523,689 size=700x243
2026-12-02 09:00:58 UTC  CROP  P08 P08_c01.jpg scan_box=855,674,1134,741 size=700x168
2026-12-02 09:00:59 UTC  CROP  P09 P09_c01.jpg scan_box=1173,746,1529,825 size=700x155
2026-12-02 09:00:59 UTC  CROP  P10 P10_c01.jpg scan_box=412,867,675,945 size=700x208
2026-12-02 09:00:59 UTC  CROP  P11 P11_c01.jpg scan_box=1051,922,1190,991 size=700x347
2026-12-02 09:00:59 UTC  CROP  P12 P12_c01.jpg scan_box=258,1024,598,1095 size=700x146
2026-12-02 09:00:59 UTC  CROP  P13 P13_c01.jpg scan_box=382,1040,878,1143 size=700x145
2026-12-02 09:00:59 UTC  CROP  P14 P14_c01.jpg scan_box=688,1125,876,1190 size=700x242
2026-12-02 09:01:00 UTC  CROP  P15 P15_c01.jpg scan_box=1296,1118,1436,1188 size=700x350
2026-12-02 09:01:00 UTC  CROP  P16 P16_c01.jpg scan_box=1558,1115,1672,1192 size=700x473
2026-12-02 09:01:00 UTC  CROP  P18 P18_c01.jpg scan_box=570,1254,1198,1365 size=700x124
2026-12-02 09:01:00 UTC  CROP  P19 P19_c01.jpg scan_box=829,1347,1492,1452 size=700x111
2026-12-02 09:01:00 UTC  CROP  P20 P20_c01.jpg scan_box=462,1602,559,1680 size=700x563
2026-12-02 09:01:01 UTC  CROP  P21 P21_c01.jpg scan_box=437,1696,722,1820 size=700x305
2026-12-02 09:01:01 UTC  CROP  P22 P22_c01.jpg scan_box=32,554,251,763 size=700x668 on=G02
2026-12-02 09:02:24 UTC  CROP  P21 P21_c02.jpg scan_box=678,1695,772,1797 size=645x700
2026-12-02 09:03:10 UTC  READINGS  places=18 letters=33 seen_sha256=b7ad43cc21e735d3b2f60c4bccb81f9545eed34046cb7b5ee0a0a02d14888f86
2026-12-02 09:04:41 UTC  CROP  P13 P13_c02.jpg scan_box=356,1047,677,1117 size=700x153
2026-12-02 09:06:08 UTC  CROP  X01 X01_c01.jpg scan_box=281,1604,451,1700 size=700x395 on=G04
2026-12-02 09:08:07 UTC  APPLY  places=18 changed=15 page_sha256=c2a5b30a26d4544ce3589527fc074e538d77b035ee902cd46040ee89a6cb9e33 answers_sha256=5abeabfb7a5bcfc3d023b3e557b8c670a76737b59c61feb9d53b952f4c3fa0ef unknown_commands=0
2026-12-02 09:08:07 UTC  DONE  all conditions hold
2026-12-02 09:38:16 UTC  APPLY  places=18 changed=15 page_sha256=c2a5b30a26d4544ce3589527fc074e538d77b035ee902cd46040ee89a6cb9e33 answers_sha256=e10570b32d53cba356e59e2c478867efafd09c636ce13142b467f536f098da1e unknown_commands=0
2026-12-02 09:38:16 UTC  DONE  all conditions hold
2026-12-02 09:39:24 UTC  DONE  all conditions hold
```
