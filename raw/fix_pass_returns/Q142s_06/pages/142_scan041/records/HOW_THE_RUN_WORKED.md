# How the run worked: Q142s_06_142_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_06_142_041

Page: cote 142, scan 41. Written by tools/done.py from out/progress.log, 2026-12-02 16:02:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:55:13 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=23
2026-12-02 15:56:36 UTC  CROP  P02 P02_c01.jpg scan_box=942,210,1171,310 size=700x306
2026-12-02 15:56:36 UTC  CROP  P02 P02_c02.jpg scan_box=878,310,1104,402 size=700x285
2026-12-02 15:56:37 UTC  CROP  P03 P03_c01.jpg scan_box=294,416,738,505 size=700x140
2026-12-02 15:56:37 UTC  CROP  P05 P05_c01.jpg scan_box=1461,420,1661,645 size=622x700
2026-12-02 15:56:37 UTC  CROP  P07 P07_c01.jpg scan_box=1276,612,1441,676 size=700x272
2026-12-02 15:56:37 UTC  CROP  P08 P08_c01.jpg scan_box=213,681,782,850 size=700x208
2026-12-02 15:56:37 UTC  CROP  P10 P10_c01.jpg scan_box=1007,879,1609,1004 size=700x145
2026-12-02 15:56:38 UTC  CROP  P12 P12_c01.jpg scan_box=286,1387,420,1490 size=700x538
2026-12-02 15:56:38 UTC  CROP  P12 P12_c02.jpg scan_box=1338,1231,1624,1355 size=700x303
2026-12-02 15:56:38 UTC  CROP  P13 P13_c01.jpg scan_box=292,1576,643,1675 size=700x197
2026-12-02 15:56:38 UTC  CROP  P14 P14_c01.jpg scan_box=673,1554,782,1627 size=700x469
2026-12-02 15:56:38 UTC  CROP  P16 P16_c01.jpg scan_box=297,1586,987,1731 size=700x147
2026-12-02 15:56:39 UTC  CROP  P17 P17_c01.jpg scan_box=605,1655,970,1760 size=700x201
2026-12-02 15:56:39 UTC  CROP  P18 P18_c01.jpg scan_box=618,1828,999,1942 size=700x209
2026-12-02 15:56:39 UTC  CROP  P18 P18_c02.jpg scan_box=605,1751,712,1837 size=700x563
2026-12-02 15:56:39 UTC  CROP  P22 P22_c01.jpg scan_box=279,2166,411,2265 size=700x525
2026-12-02 15:56:39 UTC  CROP  P22 P22_c02.jpg scan_box=1249,2061,1582,2180 size=700x250
2026-12-02 15:58:53 UTC  READINGS  places=14 letters=16 seen_sha256=4da75bbebf5d54eddadf3f7d905ae57e814dc3efe115bc2ce5e57631b1208d03
2026-12-02 16:00:15 UTC  CROP  P02 P02_c03.jpg scan_box=254,237,378,328 size=700x514
2026-12-02 16:00:15 UTC  CROP  P16 P16_c02.jpg scan_box=313,1635,644,1733 size=700x207 on=G04
2026-12-02 16:00:16 UTC  CROP  X01 X01_c01.jpg scan_box=605,1751,712,1837 size=700x563 on=G04
2026-12-02 16:02:14 UTC  APPLY  places=14 changed=11 page_sha256=e984ffe7823967cd5e5d19bf694828841b6c41f37465ea9ce2d8fff0ef1592a0 answers_sha256=d9ade4df11f217ed42ad4596f2040c985fb0b482db6f2754e3f39728a66474ee unknown_commands=0
2026-12-02 16:02:14 UTC  DONE  all conditions hold
```
