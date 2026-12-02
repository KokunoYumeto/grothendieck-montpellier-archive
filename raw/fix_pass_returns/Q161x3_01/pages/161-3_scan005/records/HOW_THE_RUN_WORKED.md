# How the run worked: Q161x3_01_161-3_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_01_161-3_005

Page: cote 161-3, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 09:46:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 7 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 9 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:16:58 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=21
2026-12-02 09:17:48 UTC  CROP  P01 P01_c01.jpg scan_box=381,251,595,300 size=700x160
2026-12-02 09:17:48 UTC  CROP  P02 P02_c01.jpg scan_box=480,381,712,447 size=700x199
2026-12-02 09:17:49 UTC  CROP  P02 P02_c02.jpg scan_box=899,381,1109,449 size=700x227
2026-12-02 09:17:49 UTC  CROP  P05 P05_c01.jpg scan_box=548,654,814,715 size=700x161
2026-12-02 09:17:49 UTC  CROP  P06 P06_c01.jpg scan_box=902,655,1196,711 size=700x133
2026-12-02 09:17:49 UTC  CROP  P07 P07_c01.jpg scan_box=402,724,1073,801 size=700x80
2026-12-02 09:17:49 UTC  CROP  P07 P07_c02.jpg scan_box=432,793,839,929 size=700x234
2026-12-02 09:17:49 UTC  CROP  P08 P08_c01.jpg scan_box=671,928,905,978 size=700x150
2026-12-02 09:17:49 UTC  CROP  P09 P09_c01.jpg scan_box=1198,1008,1404,1058 size=700x170
2026-12-02 09:17:50 UTC  CROP  P11 P11_c01.jpg scan_box=448,1204,619,1260 size=700x229
2026-12-02 09:17:50 UTC  CROP  P13 P13_c01.jpg scan_box=290,1409,717,1469 size=700x98
2026-12-02 09:17:50 UTC  CROP  P14 P14_c01.jpg scan_box=640,1589,1031,1842 size=700x453
2026-12-02 09:17:50 UTC  CROP  P15 P15_c01.jpg scan_box=266,1820,812,1897 size=700x99
2026-12-02 09:17:50 UTC  CROP  P17 P17_c01.jpg scan_box=1321,1610,1497,1661 size=700x203
2026-12-02 09:17:50 UTC  CROP  P20 P20_c01.jpg scan_box=1221,1739,1297,1784 size=700x414
2026-12-02 09:17:51 UTC  CROP  P21 P21_c01.jpg scan_box=759,1843,1175,2087 size=700x411
2026-12-02 09:17:51 UTC  CROP  P21 P21_c02.jpg scan_box=1140,1847,1440,2043 size=700x457
2026-12-02 09:17:51 UTC  CROP  X01 X01_c01.jpg scan_box=579,518,1163,585 size=700x80 on=G01
2026-12-02 09:17:51 UTC  CROP  X02 X02_c01.jpg scan_box=495,1068,1129,1120 size=700x57 on=G03
2026-12-02 09:18:51 UTC  READINGS  places=16 letters=31 seen_sha256=63cca3e464b721cada451984296f807818e679a000a2e602e7f05fd84730e222
2026-12-02 09:20:20 UTC  CROP  X03 X03_c01.jpg scan_box=342,1271,995,1338 size=700x72 on=G04
2026-12-02 09:20:20 UTC  CROP  X04 X04_c01.jpg scan_box=1063,1684,1270,1749 size=700x220 on=G05
2026-12-02 09:21:51 UTC  APPLY  places=16 changed=9 page_sha256=476ab549c74843601d0ac388089f5660f0efebe482b8429e37f61e99088c27e4 answers_sha256=15594d0f47d8b92906266e0469e0ad0f3b54550993c5adc082122352aae22934 unknown_commands=0
2026-12-02 09:21:51 UTC  DONE  all conditions hold
2026-12-02 09:46:16 UTC  DONE  all conditions hold
```
