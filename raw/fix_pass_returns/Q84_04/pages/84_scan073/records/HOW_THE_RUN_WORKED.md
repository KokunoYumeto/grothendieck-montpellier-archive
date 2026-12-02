# How the run worked: Q84_04_84_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_04_84_073

Page: cote 84, scan 73. Written by tools/done.py from out/progress.log, 2026-12-02 12:13:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 3 |
| SKELETON | 7 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 11 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:42:35 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=24
2026-12-02 11:43:26 UTC  CROP  P01 P01_c01.jpg scan_box=790,36,1126,145 size=700x227
2026-12-02 11:43:26 UTC  CROP  P04 P04_c01.jpg scan_box=677,260,1004,364 size=700x223 on=G01
2026-12-02 11:43:27 UTC  CROP  P04 P04_c02.jpg scan_box=1044,236,1615,365 size=700x158 on=G01
2026-12-02 11:43:27 UTC  CROP  P05 P05_c01.jpg scan_box=397,578,858,899 size=700x487
2026-12-02 11:43:27 UTC  CROP  P05 P05_c02.jpg scan_box=1128,571,1673,733 size=700x208
2026-12-02 11:43:27 UTC  CROP  P05 P05_c03.jpg scan_box=1137,757,1675,909 size=700x198
2026-12-02 11:43:28 UTC  CROP  P06 P06_c01.jpg scan_box=582,971,1272,1095 size=700x126
2026-12-02 11:43:28 UTC  CROP  P06 P06_c02.jpg scan_box=1251,949,1644,1045 size=700x171
2026-12-02 11:43:28 UTC  CROP  P08 P08_c01.jpg scan_box=458,1282,819,1378 size=700x186
2026-12-02 11:43:28 UTC  CROP  P09 P09_c01.jpg scan_box=1017,1354,1401,1557 size=700x370
2026-12-02 11:43:28 UTC  CROP  P11 P11_c01.jpg scan_box=277,1771,668,1858 size=700x156
2026-12-02 11:43:29 UTC  CROP  P13 P13_c01.jpg scan_box=461,1832,703,1941 size=700x315
2026-12-02 11:43:29 UTC  CROP  P14 P14_c01.jpg scan_box=679,1844,844,1925 size=700x344
2026-12-02 11:43:29 UTC  CROP  P15 P15_c01.jpg scan_box=1006,1849,1321,1940 size=700x202
2026-12-02 11:43:29 UTC  CROP  P17 P17_c01.jpg scan_box=1204,1908,1373,1984 size=700x315
2026-12-02 11:43:29 UTC  CROP  P21 P21_c01.jpg scan_box=277,2051,653,2122 size=700x132
2026-12-02 11:43:30 UTC  CROP  P22 P22_c01.jpg scan_box=504,2068,865,2144 size=700x147
2026-12-02 11:43:30 UTC  CROP  P25 P25_c01.jpg scan_box=32,245,680,511 size=700x287 on=G01
2026-12-02 11:43:30 UTC  CROP  P26 P26_c01.jpg scan_box=719,368,1166,535 size=700x262 on=G02
2026-12-02 11:43:30 UTC  CROP  P26 P26_c02.jpg scan_box=1147,368,1556,538 size=700x291 on=G02
2026-12-02 11:44:29 UTC  CROP  P05 P05_c04.jpg scan_box=1586,648,1677,734 size=700x662
2026-12-02 11:44:29 UTC  CROP  P09 P09_c02.jpg scan_box=1243,1467,1392,1539 size=700x338
2026-12-02 11:44:29 UTC  CROP  P20 P20_c01.jpg scan_box=762,1980,1139,2051 size=700x132
2026-12-02 11:45:22 UTC  READINGS  places=18 letters=35 seen_sha256=b79aafdbda687f9c292eaf9847c85d4eaf6501ec31ba9d35b8d6c78157ff46ca
2026-12-02 11:47:28 UTC  APPLY  places=18 changed=5 page_sha256=38df16777214fa87c8dd26a015558a5a6ea63f0c3dadda2534fc1c4b9eef10dd answers_sha256=39e75d6faed7258922ca0b2b972227016356c56bca072e6f1ac362c8587534d1 unknown_commands=0
2026-12-02 11:47:29 UTC  DONE  all conditions hold
2026-12-02 12:13:46 UTC  DONE  all conditions hold
```
