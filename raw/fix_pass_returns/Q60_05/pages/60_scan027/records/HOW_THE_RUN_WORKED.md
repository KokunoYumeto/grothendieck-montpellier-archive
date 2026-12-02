# How the run worked: Q60_05_60_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q60_05_60_027

Page: cote 60, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 13:29:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:04:35 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=14
2026-12-02 13:05:53 UTC  CROP  P05 P05_c01.jpg scan_box=1390,765,1617,871 size=700x327
2026-12-02 13:05:53 UTC  CROP  P05 P05_c02.jpg scan_box=1351,872,1477,944 size=700x400
2026-12-02 13:05:54 UTC  CROP  P07 P07_c01.jpg scan_box=1124,1402,1208,1546 size=408x700
2026-12-02 13:05:54 UTC  CROP  P08 P08_c01.jpg scan_box=1083,1678,1420,1766 size=700x183
2026-12-02 13:05:55 UTC  CROP  P10 P10_c01.jpg scan_box=949,1848,1131,1954 size=700x408
2026-12-02 13:05:55 UTC  CROP  P11 P11_c01.jpg scan_box=531,1955,762,2034 size=700x239
2026-12-02 13:05:56 UTC  CROP  P11 P11_c02.jpg scan_box=803,1925,1103,2014 size=700x208
2026-12-02 13:05:56 UTC  CROP  P12 P12_c01.jpg scan_box=225,2031,505,2112 size=700x202
2026-12-02 13:05:56 UTC  CROP  P13 P13_c01.jpg scan_box=695,2020,869,2093 size=700x294
2026-12-02 13:05:57 UTC  CROP  P13 P13_c02.jpg scan_box=892,2007,1149,2084 size=700x210
2026-12-02 13:05:57 UTC  CROP  P14 P14_c01.jpg scan_box=1190,1971,1660,2071 size=700x149
2026-12-02 13:05:57 UTC  CROP  P15 P15_c01.jpg scan_box=16,1840,260,2036 size=700x562 on=G04
2026-12-02 13:05:58 UTC  CROP  P16 P16_c01.jpg scan_box=795,2069,1189,2128 size=700x105 on=G04
2026-12-02 13:05:58 UTC  CROP  P17 P17_c01.jpg scan_box=984,1861,1627,2040 size=700x195 on=page.jpg
2026-12-02 13:05:58 UTC  CROP  X01 X01_c01.jpg scan_box=300,1910,573,1979 size=700x177 on=G04
2026-12-02 13:07:25 UTC  READINGS  places=11 letters=22 seen_sha256=f1ae23ce0369801896938b061ab74e98562193316a3b89467a5f73b6acadbd0b
2026-12-02 13:09:08 UTC  CROP  P16 P16_c02.jpg scan_box=18,1844,261,2038 size=700x559 on=G04
2026-12-02 13:09:08 UTC  CROP  P17 P17_c02.jpg scan_box=1081,2080,1181,2127 size=700x329 on=G04
2026-12-02 13:10:17 UTC  APPLY  places=11 changed=8 page_sha256=784ccb5428f700f625199b855e52f39d10ebd44f98ad9b63c0cf0b97e73750e3 answers_sha256=b63ffd673bb25780f5007d5fc78514e41eed091ea1177a08a1fb63456387f090 unknown_commands=0
2026-12-02 13:10:18 UTC  DONE  all conditions hold
2026-12-02 13:19:08 UTC  DONE  all conditions hold
2026-12-02 13:29:21 UTC  DONE  all conditions hold
```
