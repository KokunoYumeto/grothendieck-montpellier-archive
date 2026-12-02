# How the run worked: Q121_01_121_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_01_121_009

Page: cote 121, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 09:32:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:13:03 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=25
2026-12-02 09:14:50 UTC  CROP  P01 P01_c01.jpg scan_box=215,27,383,163 size=700x567 on=page.jpg
2026-12-02 09:14:50 UTC  CROP  P02 P02_c01.jpg scan_box=387,42,699,144 size=700x229
2026-12-02 09:14:50 UTC  CROP  P03 P03_c01.jpg scan_box=891,70,1246,159 size=700x175
2026-12-02 09:14:51 UTC  CROP  P07 P07_c01.jpg scan_box=278,506,837,629 size=700x154
2026-12-02 09:14:51 UTC  CROP  P09 P09_c01.jpg scan_box=430,792,798,904 size=700x213
2026-12-02 09:14:51 UTC  CROP  P10 P10_c01.jpg scan_box=290,1069,357,1148 size=594x700
2026-12-02 09:14:51 UTC  CROP  P11 P11_c01.jpg scan_box=341,1166,933,1246 size=700x95
2026-12-02 09:14:51 UTC  CROP  P12 P12_c01.jpg scan_box=296,1418,604,1512 size=700x214
2026-12-02 09:14:51 UTC  CROP  P13 P13_c01.jpg scan_box=1247,1393,1436,1493 size=700x370
2026-12-02 09:14:51 UTC  CROP  P14 P14_c01.jpg scan_box=564,1902,997,1993 size=700x147
2026-12-02 09:14:52 UTC  CROP  P16 P16_c01.jpg scan_box=1363,1819,1586,1969 size=700x471
2026-12-02 09:14:52 UTC  CROP  P18 P18_c01.jpg scan_box=786,1947,1487,2039 size=700x92
2026-12-02 09:14:52 UTC  CROP  P19 P19_c01.jpg scan_box=1004,2008,1079,2082 size=700x691
2026-12-02 09:14:52 UTC  CROP  P21 P21_c01.jpg scan_box=960,2102,1520,2172 size=700x88 on=G05
2026-12-02 09:14:52 UTC  CROP  P23 P23_c01.jpg scan_box=1070,2249,1221,2325 size=700x352
2026-12-02 09:14:52 UTC  CROP  P24 P24_c01.jpg scan_box=1372,2244,1551,2316 size=700x282
2026-12-02 09:14:52 UTC  CROP  P25 P25_c01.jpg scan_box=463,2300,1041,2351 size=700x62
2026-12-02 09:14:53 UTC  CROP  P25 P25_c02.jpg scan_box=1184,2300,1624,2352 size=700x83
2026-12-02 09:14:53 UTC  CROP  P26 P26_c01.jpg scan_box=15,1676,315,2246 size=368x700 on=page.jpg
2026-12-02 09:14:53 UTC  CROP  P26 P26_c02.jpg scan_box=15,1146,303,1716 size=354x700 on=page.jpg
2026-12-02 09:14:53 UTC  CROP  P26 P26_c03.jpg scan_box=19,633,299,1182 size=357x700 on=page.jpg
2026-12-02 09:15:31 UTC  CROP  P18 P18_c02.jpg scan_box=321,2069,720,2139 size=700x123
2026-12-02 09:16:35 UTC  READINGS  places=18 letters=36 seen_sha256=df5bf935aa145564d88b735a29b0c2f45ca74e87bef1bb79cebbd6d2f50173cb
2026-12-02 09:18:23 UTC  APPLY  places=18 changed=9 page_sha256=158bba7dbd54d74cb982a63851e3eeabc5682c2676f265d9b9713936d94a1526 answers_sha256=cc98765667a6b21d4c8d9f77573e56d4dec8a1976291df6de3d781243ad8bce5 unknown_commands=0
2026-12-02 09:18:23 UTC  DONE  all conditions hold
2026-12-02 09:30:31 UTC  APPLY  places=18 changed=9 page_sha256=158bba7dbd54d74cb982a63851e3eeabc5682c2676f265d9b9713936d94a1526 answers_sha256=d232f4f49275a2ea85058e61db748df645439f8ff55b3567cdc58cd4c1ca954e unknown_commands=0
2026-12-02 09:30:31 UTC  DONE  all conditions hold
2026-12-02 09:32:13 UTC  DONE  all conditions hold
```
