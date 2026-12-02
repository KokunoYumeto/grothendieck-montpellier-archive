# How the run worked: Q27_02_27_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q27_02_27_011

Page: cote 27, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 09:24:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| PLAIN | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:52:52 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=24
2026-12-02 08:54:05 UTC  CROP  P02 P02_c01.jpg scan_box=784,22,1104,91 size=700x151
2026-12-02 08:54:06 UTC  CROP  P03 P03_c01.jpg scan_box=1110,80,1289,148 size=700x266
2026-12-02 08:54:06 UTC  CROP  P05 P05_c01.jpg scan_box=590,207,962,303 size=700x181
2026-12-02 08:54:06 UTC  CROP  P06 P06_c01.jpg scan_box=1146,306,1432,376 size=700x171
2026-12-02 08:54:06 UTC  CROP  P07 P07_c01.jpg scan_box=34,297,298,664 size=504x700 on=page.jpg
2026-12-02 08:54:06 UTC  CROP  P09 P09_c01.jpg scan_box=183,320,268,395 size=700x618 on=G01
2026-12-02 08:54:06 UTC  CROP  P10 P10_c01.jpg scan_box=202,339,298,492 size=439x700 on=page.jpg
2026-12-02 08:54:07 UTC  CROP  P11 P11_c01.jpg scan_box=42,415,206,519 size=700x444 on=page.jpg
2026-12-02 08:54:07 UTC  CROP  P13 P13_c01.jpg scan_box=996,723,1370,791 size=700x127
2026-12-02 08:54:08 UTC  CROP  P15 P15_c01.jpg scan_box=103,1083,462,1343 size=700x507 on=page.jpg
2026-12-02 08:54:08 UTC  CROP  P16 P16_c01.jpg scan_box=122,1331,561,1446 size=700x183 on=page.jpg
2026-12-02 08:54:08 UTC  CROP  P18 P18_c01.jpg scan_box=1385,1101,1446,1158 size=700x654
2026-12-02 08:54:08 UTC  CROP  P19 P19_c01.jpg scan_box=1098,1152,1538,1233 size=700x129
2026-12-02 08:54:08 UTC  CROP  P20 P20_c01.jpg scan_box=661,1387,813,1429 size=700x193
2026-12-02 08:54:08 UTC  CROP  P21 P21_c01.jpg scan_box=322,1500,636,1625 size=700x279
2026-12-02 08:54:09 UTC  CROP  P22 P22_c01.jpg scan_box=948,1526,1118,1603 size=700x317
2026-12-02 08:54:09 UTC  CROP  P24 P24_c01.jpg scan_box=596,1599,1061,1687 size=700x132
2026-12-02 08:54:09 UTC  CROP  P25 P25_c01.jpg scan_box=1337,1583,1531,1636 size=700x191
2026-12-02 08:54:09 UTC  CROP  P26 P26_c01.jpg scan_box=543,1727,1114,1831 size=700x127 on=G04
2026-12-02 08:54:09 UTC  CROP  P27 P27_c01.jpg scan_box=84,1970,323,2030 size=700x176
2026-12-02 08:55:28 UTC  CROP  P27 P27_c02.jpg scan_box=583,1951,955,2045 size=700x177
2026-12-02 08:55:28 UTC  CROP  P27 P27_c03.jpg scan_box=446,2042,857,2122 size=700x136
2026-12-02 08:56:40 UTC  READINGS  places=22 letters=43 seen_sha256=7f119043411d25ad4b8df2bd19c934af49bd46cead41e3780949757553a01162
2026-12-02 08:57:58 UTC  CROP  P26 P26_c02.jpg scan_box=529,1736,643,1795 size=700x362 on=G04
2026-12-02 08:57:58 UTC  CROP  P27 P27_c04.jpg scan_box=673,2035,760,2104 size=700x555
2026-12-02 08:57:59 UTC  CROP  P29 P29_c01.jpg scan_box=1291,1843,1638,1965 size=700x246 on=G05
2026-12-02 09:00:40 UTC  APPLY  places=22 changed=11 page_sha256=2e6c0dd6b04d4bf66004f1ed044c2ef677cbad04ae1cda82b131e607de842eab answers_sha256=cb8733ee1cad006b91ebacb5bdd30ca9c395b974e0a2241fabb41de858185ae3 unknown_commands=0
2026-12-02 09:00:40 UTC  DONE  all conditions hold
2026-12-02 09:24:33 UTC  DONE  all conditions hold
```
