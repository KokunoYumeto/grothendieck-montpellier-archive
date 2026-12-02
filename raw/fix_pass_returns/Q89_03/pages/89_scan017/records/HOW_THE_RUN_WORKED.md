# How the run worked: Q89_03_89_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q89_03_89_017

Page: cote 89, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 12:52:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:39:42 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=15
2026-12-02 12:41:35 UTC  CROP  P01 P01_c01.jpg scan_box=1167,65,1362,141 size=700x273
2026-12-02 12:41:36 UTC  CROP  P02 P02_c01.jpg scan_box=1240,135,1664,264 size=700x213
2026-12-02 12:41:36 UTC  CROP  P03 P03_c01.jpg scan_box=487,322,716,414 size=700x281
2026-12-02 12:41:37 UTC  CROP  P03 P03_c02.jpg scan_box=487,274,858,332 size=700x109
2026-12-02 12:41:37 UTC  CROP  P05 P05_c01.jpg scan_box=995,563,1094,644 size=700x573
2026-12-02 12:41:37 UTC  CROP  P06 P06_c01.jpg scan_box=525,689,979,798 size=700x168
2026-12-02 12:41:38 UTC  CROP  P06 P06_c02.jpg scan_box=547,799,924,948 size=700x277
2026-12-02 12:41:38 UTC  CROP  P07 P07_c01.jpg scan_box=223,1001,392,1112 size=700x460
2026-12-02 12:41:38 UTC  CROP  P08 P08_c01.jpg scan_box=401,959,612,1057 size=700x325
2026-12-02 12:41:39 UTC  CROP  P09 P09_c01.jpg scan_box=608,1034,861,1113 size=700x219
2026-12-02 12:41:39 UTC  CROP  P10 P10_c01.jpg scan_box=601,1392,800,1513 size=700x426
2026-12-02 12:41:39 UTC  CROP  P12 P12_c01.jpg scan_box=473,1597,1042,1731 size=700x165
2026-12-02 12:41:39 UTC  CROP  P13 P13_c01.jpg scan_box=253,1844,545,2005 size=700x386
2026-12-02 12:41:40 UTC  CROP  P14 P14_c01.jpg scan_box=272,1990,396,2089 size=700x559
2026-12-02 12:41:40 UTC  CROP  P14 P14_c02.jpg scan_box=483,1977,647,2055 size=700x333
2026-12-02 12:41:40 UTC  CROP  P15 P15_c01.jpg scan_box=268,2168,885,2241 size=700x83
2026-12-02 12:41:40 UTC  CROP  P16 P16_c01.jpg scan_box=989,1227,1639,1363 size=700x146 on=G04
2026-12-02 12:41:41 UTC  CROP  P16 P16_c02.jpg scan_box=1036,1316,1667,1439 size=700x136 on=G04
2026-12-02 12:44:22 UTC  READINGS  places=14 letters=28 seen_sha256=ca8119c7b198d193af50aba0a39a0349e5b98dd0019c9a5c52abf5774a5fb74b
2026-12-02 12:49:12 UTC  APPLY  places=14 changed=5 page_sha256=4860350928861e59840bd608eb3eabffbbc5b22c2f88568b441507a1c396c608 answers_sha256=ea0b9dc806c883e0f93938071592d6479e3e71b7bfd3e5eb937049ace916fc0a unknown_commands=0
2026-12-02 12:49:12 UTC  DONE  all conditions hold
2026-12-02 12:52:55 UTC  DONE  all conditions hold
```
