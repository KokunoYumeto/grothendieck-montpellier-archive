# How the run worked: Q138_02_138_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_02_138_010

Page: cote 138, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 13:29:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:53:45 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=21
2026-12-02 12:56:04 UTC  CROP  P01 P01_c01.jpg scan_box=1255,155,1364,260 size=700x674
2026-12-02 12:56:04 UTC  CROP  P02 P02_c01.jpg scan_box=1466,175,1607,228 size=700x263
2026-12-02 12:56:05 UTC  CROP  P03 P03_c01.jpg scan_box=906,319,1090,409 size=700x342
2026-12-02 12:56:05 UTC  CROP  P04 P04_c01.jpg scan_box=183,438,323,550 size=700x560 on=page.jpg
2026-12-02 12:56:05 UTC  CROP  P04 P04_c02.jpg scan_box=706,371,792,446 size=700x610
2026-12-02 12:56:06 UTC  CROP  P07 P07_c01.jpg scan_box=281,930,501,1005 size=700x239
2026-12-02 12:56:06 UTC  CROP  P09 P09_c01.jpg scan_box=1360,917,1633,994 size=700x197
2026-12-02 12:56:06 UTC  CROP  P10 P10_c01.jpg scan_box=625,1332,767,1410 size=700x385
2026-12-02 12:56:07 UTC  CROP  P13 P13_c01.jpg scan_box=345,1585,488,1659 size=700x362
2026-12-02 12:56:07 UTC  CROP  P14 P14_c01.jpg scan_box=904,1542,993,1629 size=700x684
2026-12-02 12:56:07 UTC  CROP  P15 P15_c01.jpg scan_box=919,1665,1094,1738 size=700x292
2026-12-02 12:56:07 UTC  CROP  P17 P17_c01.jpg scan_box=1347,1715,1608,1839 size=700x333
2026-12-02 12:56:08 UTC  CROP  P20 P20_c01.jpg scan_box=298,2022,410,2099 size=700x481
2026-12-02 12:56:08 UTC  CROP  P21 P21_c01.jpg scan_box=1214,2187,1382,2296 size=700x454
2026-12-02 12:56:08 UTC  CROP  P21 P21_c02.jpg scan_box=1400,2160,1557,2231 size=700x317
2026-12-02 12:57:54 UTC  READINGS  places=14 letters=28 seen_sha256=d2d0ebf849a161df283ebffb5528c4d823fd33d6e8c8fb92cd4b1488e67ff422
2026-12-02 13:00:31 UTC  APPLY  places=14 changed=3 page_sha256=5b69ced74792e319440981bdb40bbef2797b22d594c11ace8297c0724d1b20c0 answers_sha256=b44a15f07a5951171a7dfdc0a173fc9c605054c467f4d3a15730b24c81db4add unknown_commands=0
2026-12-02 13:00:31 UTC  DONE  all conditions hold
2026-12-02 13:27:36 UTC  APPLY  places=14 changed=3 page_sha256=cd2498edbc1a49038a880f19f9190564c64ccf2d68ff83ad601421c9e82bce10 answers_sha256=c5ea69830b209fa634578bf30a76462e48cd760ca9067ae2ce10514946577e37 unknown_commands=0
2026-12-02 13:27:36 UTC  DONE  all conditions hold
2026-12-02 13:29:00 UTC  DONE  all conditions hold
```
