# How the run worked: Q154_05_154_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q154_05_154_068

Page: cote 154, scan 68. Written by tools/done.py from out/progress.log, 2026-12-02 09:08:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| changed, without a close-up | 1 |
| kept, on a close-up | 10 |

Changed without a close-up: P01 (none (G01 x0.61)).

## The log

```
2026-12-02 08:41:28 UTC  PLACES  places=21 pictures=3 his=0 placed_by_map=29
2026-12-02 08:42:28 UTC  CROP  P03 P03_c01.jpg scan_box=289,244,803,349 size=700x143
2026-12-02 08:42:28 UTC  CROP  P05 P05_c01.jpg scan_box=449,440,587,547 size=700x543
2026-12-02 08:42:29 UTC  CROP  P06 P06_c01.jpg scan_box=843,646,1347,773 size=700x176 on=G02
2026-12-02 08:42:29 UTC  CROP  P07 P07_c01.jpg scan_box=749,788,1183,904 size=700x187 on=G02
2026-12-02 08:42:29 UTC  CROP  P08 P08_c01.jpg scan_box=1117,887,1387,999 size=700x290 on=G02
2026-12-02 08:42:29 UTC  CROP  P09 P09_c01.jpg scan_box=164,1003,815,1101 size=700x105 on=G02
2026-12-02 08:42:29 UTC  CROP  P09 P09_c02.jpg scan_box=390,1102,861,1201 size=700x147 on=G02
2026-12-02 08:42:29 UTC  CROP  P09 P09_c03.jpg scan_box=894,1077,1389,1193 size=700x164 on=G02
2026-12-02 08:42:30 UTC  CROP  P11 P11_c01.jpg scan_box=908,1321,1130,1420 size=700x312
2026-12-02 08:42:30 UTC  CROP  P13 P13_c01.jpg scan_box=1147,1741,1381,1852 size=700x332 on=G03
2026-12-02 08:42:30 UTC  CROP  P14 P14_c01.jpg scan_box=165,1963,332,2070 size=700x449 on=G03
2026-12-02 08:42:30 UTC  CROP  P15 P15_c01.jpg scan_box=1005,1956,1259,2070 size=700x314 on=G03
2026-12-02 08:42:30 UTC  CROP  P16 P16_c01.jpg scan_box=57,1970,690,2183 size=700x236 on=page.jpg
2026-12-02 08:42:30 UTC  CROP  P17 P17_c01.jpg scan_box=1683,151,1795,249 size=700x612 on=G01
2026-12-02 08:42:31 UTC  CROP  P19 P19_c01.jpg scan_box=2074,259,2508,357 size=700x158 on=G01
2026-12-02 08:42:31 UTC  CROP  P20 P20_c01.jpg scan_box=2380,352,2491,445 size=700x586 on=G01
2026-12-02 08:42:31 UTC  CROP  P21 P21_c01.jpg scan_box=2064,553,2755,665 size=700x113 on=G01
2026-12-02 08:42:31 UTC  CROP  P22 P22_c01.jpg scan_box=2153,1023,2462,1124 size=700x229 on=G02
2026-12-02 08:42:31 UTC  CROP  P25 P25_c01.jpg scan_box=2130,1216,2711,1325 size=700x131 on=G03
2026-12-02 08:42:31 UTC  CROP  P26 P26_c01.jpg scan_box=2300,1319,2739,1422 size=700x164
2026-12-02 08:42:32 UTC  CROP  P27 P27_c01.jpg scan_box=1817,1427,1933,1508 size=700x489
2026-12-02 08:42:32 UTC  CROP  P28 P28_c01.jpg scan_box=2670,1403,2939,1504 size=700x263
2026-12-02 08:43:34 UTC  READINGS  places=21 letters=40 seen_sha256=d6c4bfb80c09f22422eeeec8b6e74cf65df6172f49aea792a2eaa61c455f9681
2026-12-02 08:50:24 UTC  CROP  P09 P09_c04.jpg scan_box=171,1076,515,1238 size=700x330 on=G02
2026-12-02 08:50:24 UTC  CROP  P19 P19_c02.jpg scan_box=2051,257,2516,357 size=700x151 on=G01
2026-12-02 08:50:24 UTC  CROP  X01 X01_c01.jpg scan_box=165,1844,500,1960 size=700x242 on=G03
2026-12-02 08:52:08 UTC  CROP  X02 X02_c01.jpg scan_box=1910,548,2405,669 size=700x171 on=G01
2026-12-02 08:52:08 UTC  CROP  X03 X03_c01.jpg scan_box=1975,1330,2314,1411 size=700x167 on=G03
2026-12-02 08:53:49 UTC  APPLY-STOPPED  out/extra.tsv, row 3: the text under `before` stands 2 times in sealed/base.tex; give a stretch that stands there once, copied exactly (a word or two beside it as they stand, in both columns).
2026-12-02 08:55:44 UTC  APPLY-STOPPED  out/extra.tsv, row 3: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 08:56:06 UTC  APPLY  places=21 changed=14 page_sha256=ce27f8c28017da3bbd392db72b338d91e043c3054209c6a97c5e34efac97e054 answers_sha256=cff133393aa2a98d80af7566f0954dccf2ea99f0c2624518395d3d7aecb8c9eb unknown_commands=0
2026-12-02 08:56:06 UTC  DONE  all conditions hold
2026-12-02 09:08:21 UTC  DONE  all conditions hold
```
