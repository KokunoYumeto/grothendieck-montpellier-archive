# How the run worked: Q156x5s_01_156-5_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5s_01_156-5_006

Page: cote 156-5, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 16:35:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:00:13 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=21
2026-12-02 16:02:22 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=21
2026-12-02 16:03:37 UTC  CROP  P01 P01_c01.jpg scan_box=575,114,695,197 size=700x484
2026-12-02 16:03:37 UTC  CROP  P02 P02_c01.jpg scan_box=457,239,544,306 size=700x539
2026-12-02 16:03:37 UTC  CROP  P03 P03_c01.jpg scan_box=290,347,437,413 size=700x314
2026-12-02 16:03:38 UTC  CROP  P07 P07_c01.jpg scan_box=639,627,740,720 size=700x645
2026-12-02 16:03:38 UTC  CROP  P08 P08_c01.jpg scan_box=459,1067,587,1136 size=700x377
2026-12-02 16:03:38 UTC  CROP  P09 P09_c01.jpg scan_box=373,1133,628,1223 size=700x247
2026-12-02 16:03:38 UTC  CROP  P14 P14_c01.jpg scan_box=386,1495,486,1556 size=700x427
2026-12-02 16:03:38 UTC  CROP  P15 P15_c01.jpg scan_box=904,1543,1087,1621 size=700x298
2026-12-02 16:03:38 UTC  CROP  P16 P16_c01.jpg scan_box=1460,1649,1630,1731 size=700x338
2026-12-02 16:03:39 UTC  CROP  P18 P18_c01.jpg scan_box=1117,1832,1230,1915 size=700x514
2026-12-02 16:03:39 UTC  CROP  P19 P19_c01.jpg scan_box=1162,1936,1370,2006 size=700x236 on=G05
2026-12-02 16:03:39 UTC  CROP  P20 P20_c01.jpg scan_box=1221,2123,1399,2232 size=700x429
2026-12-02 16:03:39 UTC  CROP  P21 P21_c01.jpg scan_box=406,2235,991,2326 size=700x109
2026-12-02 16:03:39 UTC  CROP  P21 P21_c02.jpg scan_box=1066,2294,1311,2351 size=700x163
2026-12-02 16:05:28 UTC  READINGS  places=13 letters=14 seen_sha256=c37a9e4def5bbafe08a5e00e1ef8b240e4bb9c35cbead3fd9ea1a8cb89ef13bd
2026-12-02 16:23:04 UTC  CROP  X01 X01_c01.jpg scan_box=1087,547,1226,598 size=700x257 on=G02
2026-12-02 16:23:04 UTC  CROP  X02 X02_c01.jpg scan_box=1028,1039,1194,1100 size=700x257 on=G03
2026-12-02 16:24:23 UTC  APPLY  places=13 changed=10 page_sha256=045657a265a97f0ce4b2c1fb7ba4ab280c08aa608db832b4b60bbea6ec293fa0 answers_sha256=5b2b8cfd2e0c7ce6037d06302ded7e2c55556671c8097408344eb4ed661378f5 unknown_commands=0
2026-12-02 16:24:23 UTC  DONE  all conditions hold
2026-12-02 16:35:20 UTC  DONE  all conditions hold
```
