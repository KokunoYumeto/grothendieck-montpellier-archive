# How the run worked: Q133_02_133_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q133_02_133_019

Page: cote 133, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 13:28:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:02:16 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=12
2026-12-02 13:04:07 UTC  CROP  P01 P01_c01.jpg scan_box=490,39,678,104 size=700x242
2026-12-02 13:04:07 UTC  CROP  P01 P01_c02.jpg scan_box=1210,36,1490,199 size=700x408
2026-12-02 13:04:08 UTC  CROP  P02 P02_c01.jpg scan_box=136,233,721,351 size=700x141
2026-12-02 13:04:08 UTC  CROP  P02 P02_c02.jpg scan_box=812,206,1290,337 size=700x192
2026-12-02 13:04:08 UTC  CROP  P03 P03_c01.jpg scan_box=444,346,800,442 size=700x189
2026-12-02 13:04:09 UTC  CROP  P03 P03_c02.jpg scan_box=811,333,1174,447 size=700x220
2026-12-02 13:04:09 UTC  CROP  P04 P04_c01.jpg scan_box=856,707,1415,821 size=700x143
2026-12-02 13:04:09 UTC  CROP  P06 P06_c01.jpg scan_box=273,940,932,1226 size=700x304
2026-12-02 13:04:10 UTC  CROP  P06 P06_c02.jpg scan_box=1013,986,1403,1134 size=700x266
2026-12-02 13:04:10 UTC  CROP  P07 P07_c01.jpg scan_box=450,1295,1181,1438 size=700x137
2026-12-02 13:04:10 UTC  CROP  P08 P08_c01.jpg scan_box=401,1467,615,1546 size=700x258 on=G03
2026-12-02 13:04:10 UTC  CROP  P08 P08_c02.jpg scan_box=680,1453,1253,1621 size=700x205 on=G03
2026-12-02 13:04:11 UTC  CROP  P10 P10_c01.jpg scan_box=234,1785,886,2003 size=700x234
2026-12-02 13:04:11 UTC  CROP  P11 P11_c01.jpg scan_box=326,2153,945,2343 size=700x215 on=G04
2026-12-02 13:04:11 UTC  CROP  P12 P12_c01.jpg scan_box=1097,2050,1452,2304 size=700x501 on=G03
2026-12-02 13:04:12 UTC  CROP  X01 X01_c01.jpg scan_box=242,1351,358,1434 size=700x501 on=G02
2026-12-02 13:06:28 UTC  READINGS  places=10 letters=19 seen_sha256=b32f347844a1b310d57695bbc66e3cdb3cb65aa47637e27192fbeafd765b3edc
2026-12-02 13:08:55 UTC  APPLY  places=10 changed=8 page_sha256=5e281bac52d0593f6cb0d2dcb291cd476479def5c81451d5aeb172a23b6a921e answers_sha256=b43c54ab180c5ef345c54e1f735ea36c77386458663008b86977049af7467adf unknown_commands=0
2026-12-02 13:08:55 UTC  DONE  all conditions hold
2026-12-02 13:26:40 UTC  APPLY  places=10 changed=8 page_sha256=5e281bac52d0593f6cb0d2dcb291cd476479def5c81451d5aeb172a23b6a921e answers_sha256=359bdb6e141dd66c4d27262b4f4dbc42dd2b15955a7ee17f1af906ff37d510e7 unknown_commands=0
2026-12-02 13:26:40 UTC  DONE  all conditions hold
2026-12-02 13:28:06 UTC  DONE  all conditions hold
```
