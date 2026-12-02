# How the run worked: Q93_31_93_118

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_31_93_118

Page: cote 93, scan 118. Written by tools/done.py from out/progress.log, 2026-12-02 09:33:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:44:40 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=23
2026-12-02 08:45:22 UTC  CROP  P02 P02_c01.jpg scan_box=878,21,1106,103 size=700x252
2026-12-02 08:45:22 UTC  CROP  P03 P03_c01.jpg scan_box=556,91,721,161 size=700x297
2026-12-02 08:45:23 UTC  CROP  P05 P05_c01.jpg scan_box=650,382,1010,476 size=700x183
2026-12-02 08:45:23 UTC  CROP  P05 P05_c02.jpg scan_box=1168,334,1330,413 size=700x341
2026-12-02 08:45:23 UTC  CROP  P06 P06_c01.jpg scan_box=1217,545,1497,667 size=700x305
2026-12-02 08:45:23 UTC  CROP  P06 P06_c02.jpg scan_box=395,535,869,684 size=700x220 on=page.jpg
2026-12-02 08:45:23 UTC  CROP  P07 P07_c01.jpg scan_box=432,871,615,938 size=700x256
2026-12-02 08:45:24 UTC  CROP  P08 P08_c01.jpg scan_box=192,922,759,997 size=700x93
2026-12-02 08:45:24 UTC  CROP  P15 P15_c01.jpg scan_box=1080,1277,1395,1367 size=700x200
2026-12-02 08:45:24 UTC  CROP  P16 P16_c01.jpg scan_box=900,1417,1382,1481 size=700x93
2026-12-02 08:45:24 UTC  CROP  P17 P17_c01.jpg scan_box=852,1471,936,1535 size=700x533
2026-12-02 08:45:24 UTC  CROP  P19 P19_c01.jpg scan_box=882,1568,1408,1668 size=700x133
2026-12-02 08:45:24 UTC  CROP  P22 P22_c01.jpg scan_box=634,1860,818,1911 size=700x194
2026-12-02 08:45:24 UTC  CROP  P23 P23_c01.jpg scan_box=604,1894,1030,1985 size=700x150
2026-12-02 08:45:25 UTC  CROP  P23 P23_c02.jpg scan_box=680,1951,1410,2158 size=700x198 on=page.jpg
2026-12-02 08:45:25 UTC  CROP  P25 P25_c01.jpg scan_box=347,33,485,144 size=700x563 on=page.jpg
2026-12-02 08:46:19 UTC  CROP  P23 P23_c03.jpg scan_box=458,1877,1132,2140 size=700x273 on=page.jpg
2026-12-02 08:46:21 UTC  READINGS  places=13 letters=26 seen_sha256=e7fc9e771322d12c43ae10940c98b1cfb7c43a51ff507750146f45c2e318fbca
2026-12-02 08:48:56 UTC  APPLY  places=13 changed=8 page_sha256=79e48651397049984ecd12e206608968ff6e58acbe740d890d2e98e6c89ef28f answers_sha256=dbfb94cd0cf7cf1a8e56b7d667c8afd52a1f1c39b99eb01994b4fbb191f62b5f unknown_commands=0
2026-12-02 08:48:56 UTC  DONE  all conditions hold
2026-12-02 09:33:31 UTC  DONE  all conditions hold
```
