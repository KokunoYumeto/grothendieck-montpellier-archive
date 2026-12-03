# How the run worked: Q156x8_21_156-8_107

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_21_156-8_107

Page: cote 156-8, scan 107. Written by tools/done.py from out/progress.log, 2026-12-03 14:25:29 UTC.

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
| a letter | 4 |
| mine | 7 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:16:58 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=18
2026-12-03 14:17:55 UTC  CROP  P01 P01_c01.jpg scan_box=1087,145,1305,216 size=700x228
2026-12-03 14:17:55 UTC  CROP  P02 P02_c01.jpg scan_box=893,207,1003,297 size=700x573
2026-12-03 14:17:55 UTC  CROP  P03 P03_c01.jpg scan_box=589,318,672,392 size=700x624
2026-12-03 14:17:56 UTC  CROP  P04 P04_c01.jpg scan_box=853,306,949,389 size=700x605
2026-12-03 14:17:56 UTC  CROP  P05 P05_c01.jpg scan_box=953,311,1090,383 size=700x368
2026-12-03 14:17:56 UTC  CROP  P06 P06_c01.jpg scan_box=563,396,676,469 size=700x452
2026-12-03 14:17:56 UTC  CROP  P07 P07_c01.jpg scan_box=557,505,949,623 size=700x211
2026-12-03 14:17:56 UTC  CROP  P08 P08_c01.jpg scan_box=446,694,536,780 size=700x669
2026-12-03 14:17:56 UTC  CROP  P09 P09_c01.jpg scan_box=891,856,1073,995 size=700x535
2026-12-03 14:17:57 UTC  CROP  P10 P10_c01.jpg scan_box=670,1038,1255,1151 size=700x135
2026-12-03 14:17:57 UTC  CROP  P10 P10_c02.jpg scan_box=1233,1019,1652,1131 size=700x187
2026-12-03 14:17:57 UTC  CROP  P11 P11_c01.jpg scan_box=456,1146,767,1231 size=700x191
2026-12-03 14:17:57 UTC  CROP  P12 P12_c01.jpg scan_box=287,1241,486,1347 size=700x373
2026-12-03 14:17:57 UTC  CROP  P14 P14_c01.jpg scan_box=281,1432,525,1561 size=700x370
2026-12-03 14:17:57 UTC  CROP  P16 P16_c01.jpg scan_box=1384,1519,1483,1595 size=700x537
2026-12-03 14:17:58 UTC  CROP  P17 P17_c01.jpg scan_box=314,1707,446,1785 size=700x414
2026-12-03 14:17:58 UTC  CROP  P18 P18_c01.jpg scan_box=507,1869,744,2041 size=700x508
2026-12-03 14:17:58 UTC  CROP  P18 P18_c02.jpg scan_box=971,1791,1227,1973 size=700x498
2026-12-03 14:17:58 UTC  CROP  P19 P19_c01.jpg scan_box=533,2200,1051,2349 size=700x201 on=page.jpg
2026-12-03 14:17:58 UTC  CROP  P19 P19_c02.jpg scan_box=1063,2184,1669,2361 size=700x204 on=page.jpg
2026-12-03 14:17:58 UTC  CROP  P20 P20_c01.jpg scan_box=32,917,694,1443 size=700x556 on=page.jpg
2026-12-03 14:17:59 UTC  CROP  P20 P20_c02.jpg scan_box=16,1374,614,1944 size=700x667 on=page.jpg
2026-12-03 14:18:57 UTC  CROP  P12 P12_c02.jpg scan_box=301,1219,532,1358 size=700x421
2026-12-03 14:19:37 UTC  READINGS  places=19 letters=34 seen_sha256=e2e762625686cb5b84f6f7022b6807cb187a0b9cacde170769419d1cc0a6c35a
2026-12-03 14:22:25 UTC  CROP  X01 X01_c01.jpg scan_box=883,1541,1049,1633 size=700x388 on=G03
2026-12-03 14:25:29 UTC  APPLY  places=19 changed=13 page_sha256=44f8ed0f6fe67799718e59f468219e26c6e6bf9c58cb66a7143a7b8f8fbff998 answers_sha256=84bf1f49dc3870f87261afa7c2d286ec0a10a3c4ce3d8bacbcc9bb3ded14605f unknown_commands=0
2026-12-03 14:25:29 UTC  DONE  all conditions hold
```
