# How the run worked: Q142s_05_142_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_05_142_036

Page: cote 142, scan 36. Written by tools/done.py from out/progress.log, 2026-12-02 16:27:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 5 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:02:05 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=27
2026-12-02 16:03:40 UTC  CROP  P01 P01_c01.jpg scan_box=756,154,1012,280 size=700x345
2026-12-02 16:03:40 UTC  CROP  P01 P01_c02.jpg scan_box=1114,250,1386,367 size=700x301
2026-12-02 16:03:40 UTC  CROP  P02 P02_c01.jpg scan_box=308,282,523,349 size=700x218
2026-12-02 16:03:40 UTC  CROP  P03 P03_c01.jpg scan_box=291,374,406,460 size=700x523
2026-12-02 16:03:40 UTC  CROP  P05 P05_c01.jpg scan_box=614,493,751,582 size=700x455
2026-12-02 16:03:41 UTC  CROP  P06 P06_c01.jpg scan_box=319,602,399,679 size=700x674
2026-12-02 16:03:41 UTC  CROP  P07 P07_c01.jpg scan_box=304,757,428,826 size=700x390
2026-12-02 16:03:41 UTC  CROP  P08 P08_c01.jpg scan_box=1182,780,1554,925 size=700x273
2026-12-02 16:03:41 UTC  CROP  P13 P13_c01.jpg scan_box=705,1255,928,1333 size=700x245 on=G03
2026-12-02 16:03:41 UTC  CROP  P15 P15_c01.jpg scan_box=472,1384,611,1462 size=700x393
2026-12-02 16:03:41 UTC  CROP  P18 P18_c01.jpg scan_box=335,1645,1441,1791 size=700x92 on=G04
2026-12-02 16:03:42 UTC  CROP  P20 P20_c01.jpg scan_box=1077,1697,1544,1793 size=700x144
2026-12-02 16:03:42 UTC  CROP  P22 P22_c01.jpg scan_box=1575,1887,1663,1981 size=655x700
2026-12-02 16:03:42 UTC  CROP  P23 P23_c01.jpg scan_box=330,2176,671,2258 size=700x168
2026-12-02 16:03:42 UTC  CROP  P24 P24_c01.jpg scan_box=1129,2099,1285,2206 size=700x480
2026-12-02 16:03:42 UTC  CROP  P25 P25_c01.jpg scan_box=1326,2086,1663,2178 size=700x191
2026-12-02 16:03:42 UTC  CROP  P27 P27_c01.jpg scan_box=1409,2267,1663,2338 size=700x196
2026-12-02 16:03:42 UTC  CROP  X01 X01_c01.jpg scan_box=906,1950,1142,2027 size=700x228 on=G05
2026-12-02 16:05:50 UTC  READINGS  places=17 letters=22 seen_sha256=723c6b72f326deb20d7be9a72b1f756dbbe55f307efa2ba1725e175c5df66832
2026-12-02 16:22:47 UTC  CROP  X01 X01_c02.jpg scan_box=769,1418,1019,1525 size=700x300 on=G03
2026-12-02 16:22:47 UTC  CROP  X02 X02_c01.jpg scan_box=798,1567,1070,1670 size=700x265 on=G03
2026-12-02 16:22:47 UTC  CROP  X03 X03_c01.jpg scan_box=728,1745,1012,1860 size=700x283 on=G04
2026-12-02 16:22:47 UTC  CROP  X04 X04_c01.jpg scan_box=852,1823,1047,1957 size=700x481 on=G04
2026-12-02 16:22:47 UTC  CROP  X05 X05_c01.jpg scan_box=581,2227,789,2312 size=700x286 on=G05
2026-12-02 16:24:13 UTC  CROP  X06 X06_c01.jpg scan_box=485,2151,703,2332 size=700x581 on=G05
2026-12-02 16:25:38 UTC  APPLY  places=17 changed=18 page_sha256=3b61968153acecd36df609d38dead8c5a9f33de5b8810ce2e803d7a8da6d2751 answers_sha256=f73cac2fe8e4813fff1840de7ab3fd5a2aeaa394b7fb037985b2333b29be515e unknown_commands=0
2026-12-02 16:25:38 UTC  DONE  all conditions hold
2026-12-02 16:27:22 UTC  DONE  all conditions hold
```
