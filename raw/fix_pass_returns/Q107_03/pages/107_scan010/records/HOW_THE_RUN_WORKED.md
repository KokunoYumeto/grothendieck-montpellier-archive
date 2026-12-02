# How the run worked: Q107_03_107_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q107_03_107_010

Page: cote 107, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 20:13:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:56:42 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=21
2026-12-02 19:58:27 UTC  CROP  P01 P01_c01.jpg scan_box=1398,297,1690,434 size=700x328
2026-12-02 19:58:27 UTC  CROP  P01 P01_c02.jpg scan_box=339,392,641,511 size=700x276
2026-12-02 19:58:28 UTC  CROP  P02 P02_c01.jpg scan_box=1118,408,1218,493 size=700x595
2026-12-02 19:58:28 UTC  CROP  P03 P03_c01.jpg scan_box=1297,427,1680,507 size=700x146
2026-12-02 19:58:29 UTC  CROP  P04 P04_c01.jpg scan_box=1785,394,2211,530 size=700x223 on=page.jpg
2026-12-02 19:58:29 UTC  CROP  P05 P05_c01.jpg scan_box=313,538,722,630 size=700x157
2026-12-02 19:58:29 UTC  CROP  P06 P06_c01.jpg scan_box=745,528,1172,631 size=700x169
2026-12-02 19:58:30 UTC  CROP  P07 P07_c01.jpg scan_box=498,662,954,799 size=700x210
2026-12-02 19:58:30 UTC  CROP  P09 P09_c01.jpg scan_box=1292,765,1707,864 size=700x167
2026-12-02 19:58:31 UTC  CROP  P12 P12_c01.jpg scan_box=1176,1379,1536,1508 size=700x251
2026-12-02 19:58:31 UTC  CROP  P13 P13_c01.jpg scan_box=1560,1396,1914,1509 size=700x223
2026-12-02 19:58:32 UTC  CROP  P14 P14_c01.jpg scan_box=1275,1555,1718,1697 size=700x224
2026-12-02 19:58:32 UTC  CROP  P14 P14_c02.jpg scan_box=1821,1554,2041,1694 size=700x445
2026-12-02 19:58:33 UTC  CROP  P15 P15_c01.jpg scan_box=671,1812,996,1918 size=700x228
2026-12-02 19:58:33 UTC  CROP  P16 P16_c01.jpg scan_box=604,2061,962,2165 size=700x203
2026-12-02 19:58:34 UTC  CROP  P17 P17_c01.jpg scan_box=726,2283,1304,2371 size=700x107
2026-12-02 19:58:34 UTC  CROP  P18 P18_c01.jpg scan_box=764,2369,1269,2473 size=700x144
2026-12-02 19:58:35 UTC  CROP  P18 P18_c02.jpg scan_box=1262,2363,1613,2544 size=700x361
2026-12-02 19:58:35 UTC  CROP  P19 P19_c01.jpg scan_box=1086,2550,1235,2657 size=700x503
2026-12-02 19:58:36 UTC  CROP  P20 P20_c01.jpg scan_box=1433,2552,1754,2662 size=700x240
2026-12-02 19:58:36 UTC  CROP  P21 P21_c01.jpg scan_box=1211,2659,1661,2777 size=700x184
2026-12-02 19:58:36 UTC  CROP  P22 P22_c01.jpg scan_box=1672,2350,2152,2512 size=700x236 on=G06
2026-12-02 19:58:37 UTC  CROP  P22 P22_c02.jpg scan_box=1876,2488,2214,2582 size=700x195 on=G06
2026-12-02 20:00:37 UTC  READINGS  places=19 letters=36 seen_sha256=a09a4cc268b64f50a816cebcaf2b689171a42df37422c128915988afcb51b9a8
2026-12-02 20:03:46 UTC  CROP  X01 X01_c01.jpg scan_box=374,2165,1100,2272 size=700x103 on=G05
2026-12-02 20:08:00 UTC  APPLY  places=19 changed=8 page_sha256=ebc18d41e2ac8f1bdfc9cd346fd0ca1562bb6f9642479b14ff7da1e3082d115a answers_sha256=de633a47cbb58c016acf3aa3ee4cd56f7a0818f5a31554e5a557445c9842ebdf unknown_commands=1
2026-12-02 20:08:00 UTC  DONE  all conditions hold
2026-12-02 20:08:18 UTC  APPLY  places=19 changed=8 page_sha256=9b864fcce34bd94ac2f788490f0cfa890f439225a6656a029009cf385f0ab842 answers_sha256=506cbb50c9ce728577c84ee964ea570e3cb717b2eff69b896234c93b5144cab1 unknown_commands=0
2026-12-02 20:08:18 UTC  DONE  all conditions hold
2026-12-02 20:13:37 UTC  DONE  all conditions hold
```
