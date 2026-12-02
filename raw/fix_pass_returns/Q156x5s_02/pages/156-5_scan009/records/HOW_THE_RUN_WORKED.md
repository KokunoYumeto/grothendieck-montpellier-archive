# How the run worked: Q156x5s_02_156-5_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5s_02_156-5_009

Page: cote 156-5, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 15:45:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 13 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:39:07 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=19
2026-12-02 15:40:19 UTC  CROP  P01 P01_c01.jpg scan_box=644,139,791,236 size=700x462
2026-12-02 15:40:19 UTC  CROP  P02 P02_c01.jpg scan_box=839,488,1068,591 size=700x315
2026-12-02 15:40:19 UTC  CROP  P03 P03_c01.jpg scan_box=273,577,633,729 size=700x296
2026-12-02 15:40:19 UTC  CROP  P04 P04_c01.jpg scan_box=264,706,395,816 size=700x588
2026-12-02 15:40:20 UTC  CROP  P05 P05_c01.jpg scan_box=990,717,1616,814 size=700x108
2026-12-02 15:40:20 UTC  CROP  P06 P06_c01.jpg scan_box=262,913,412,1070 size=669x700
2026-12-02 15:40:20 UTC  CROP  P09 P09_c01.jpg scan_box=1275,1322,1515,1430 size=700x315
2026-12-02 15:40:20 UTC  CROP  P12 P12_c01.jpg scan_box=325,1738,1162,1881 size=700x120
2026-12-02 15:40:20 UTC  CROP  P13 P13_c01.jpg scan_box=272,1881,1014,2008 size=700x120
2026-12-02 15:40:21 UTC  CROP  P14 P14_c01.jpg scan_box=1038,1891,1372,2016 size=700x262
2026-12-02 15:40:21 UTC  CROP  P15 P15_c01.jpg scan_box=314,2135,625,2231 size=700x216
2026-12-02 15:40:21 UTC  CROP  P16 P16_c01.jpg scan_box=649,2174,844,2282 size=700x388
2026-12-02 15:40:21 UTC  CROP  P16 P16_c02.jpg scan_box=1039,2074,1185,2174 size=700x479
2026-12-02 15:40:21 UTC  CROP  P18 P18_c01.jpg scan_box=329,2260,1019,2342 size=700x83
2026-12-02 15:41:19 UTC  CROP  P13 P13_c02.jpg scan_box=1434,1690,1677,1861 size=700x493
2026-12-02 15:42:05 UTC  READINGS  places=13 letters=15 seen_sha256=1cc44fe8fdd357be665bfa4b11b7914fc472b37e72c128671a668189b689b501
2026-12-02 15:43:28 UTC  CROP  X01 X01_c01.jpg scan_box=304,1706,420,1793 size=700x525 on=G04
2026-12-02 15:43:28 UTC  CROP  X02 X02_c01.jpg scan_box=1142,1741,1348,1824 size=700x282 on=G04
2026-12-02 15:45:00 UTC  APPLY  places=13 changed=13 page_sha256=21099d5352408ee7f0f64737f886745fe40624117a29d4b817abd43ba9db5748 answers_sha256=83da6e34967001cbc8dcaf9d415d38aeb9b532e6ae39ca8b7188310caee04334 unknown_commands=0
2026-12-02 15:45:00 UTC  DONE  all conditions hold
```
