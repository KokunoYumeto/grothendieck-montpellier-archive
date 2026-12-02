# How the run worked: Q14_09_14_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_09_14_021

Page: cote 14, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 7 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:25:47 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=22
2026-12-02 11:27:53 UTC  CROP  P02 P02_c01.jpg scan_box=1192,89,1365,146 size=700x231 on=G01
2026-12-02 11:27:53 UTC  CROP  P03 P03_c01.jpg scan_box=516,335,889,413 size=700x146 on=G01
2026-12-02 11:27:53 UTC  CROP  P03 P03_c02.jpg scan_box=956,406,1217,494 size=700x236 on=G01
2026-12-02 11:27:54 UTC  CROP  P04 P04_c01.jpg scan_box=1022,499,1190,536 size=700x154 on=G02
2026-12-02 11:27:54 UTC  CROP  P06 P06_c01.jpg scan_box=557,624,808,683 size=700x165 on=G02
2026-12-02 11:27:54 UTC  CROP  P07 P07_c01.jpg scan_box=842,624,992,691 size=700x313 on=G02
2026-12-02 11:27:54 UTC  CROP  P08 P08_c01.jpg scan_box=1048,611,1226,701 size=700x354 on=G02
2026-12-02 11:27:54 UTC  CROP  P09 P09_c01.jpg scan_box=1370,609,1611,677 size=700x198 on=G02
2026-12-02 11:27:54 UTC  CROP  P12 P12_c01.jpg scan_box=674,1068,929,1136 size=700x187 on=G03
2026-12-02 11:27:55 UTC  CROP  P14 P14_c01.jpg scan_box=949,1207,1223,1302 size=700x243 on=G03
2026-12-02 11:27:55 UTC  CROP  P16 P16_c01.jpg scan_box=573,1598,747,1676 size=700x314 on=G04
2026-12-02 11:27:55 UTC  CROP  P17 P17_c01.jpg scan_box=286,1731,364,1782 size=700x458 on=G04
2026-12-02 11:27:55 UTC  CROP  P18 P18_c01.jpg scan_box=902,1749,1000,1806 size=700x407 on=G04
2026-12-02 11:27:55 UTC  CROP  P20 P20_c01.jpg scan_box=1341,1892,1493,1954 size=700x286 on=G05
2026-12-02 11:27:55 UTC  CROP  P21 P21_c01.jpg scan_box=560,2030,705,2082 size=700x251 on=G05
2026-12-02 11:27:55 UTC  CROP  P22 P22_c01.jpg scan_box=999,1991,1602,2051 size=700x70 on=G05
2026-12-02 11:27:56 UTC  CROP  P24 P24_c01.jpg scan_box=126,647,464,897 size=700x518 on=G02
2026-12-02 11:28:35 UTC  READINGS  places=16 letters=30 seen_sha256=2a1726b634fd878eff6bf044bd9bfcf43bc0686dc7da40956fcac6591ac722c0
2026-12-02 11:29:55 UTC  CROP  P15 P15_c01.jpg scan_box=907,1355,1148,1422 size=700x195 on=G03
2026-12-02 11:29:55 UTC  CROP  X01 X01_c01.jpg scan_box=990,2061,1155,2116 size=700x233 on=G05
2026-12-02 11:31:31 UTC  APPLY  places=16 changed=10 page_sha256=c3f7193196947a8af405ca7f30dd2debab8294ff0ce21c0a11f7ece7742d82f5 answers_sha256=5c60682aa71cb9f2c52e8be86e9a108f57111a0d77dd61fdca8c91304bc1e236 unknown_commands=0
2026-12-02 11:31:31 UTC  DONE  all conditions hold
2026-12-02 12:10:35 UTC  DONE  all conditions hold
```
