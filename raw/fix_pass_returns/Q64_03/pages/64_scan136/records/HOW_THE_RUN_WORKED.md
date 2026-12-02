# How the run worked: Q64_03_64_136

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_03_64_136

Page: cote 64, scan 136. Written by tools/done.py from out/progress.log, 2026-12-02 13:06:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 5 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:21:40 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=18
2026-12-02 12:23:40 UTC  CROP  P01 P01_c01.jpg scan_box=537,85,820,165 size=700x198
2026-12-02 12:23:40 UTC  CROP  P05 P05_c01.jpg scan_box=581,801,847,875 size=700x195
2026-12-02 12:23:40 UTC  CROP  P06 P06_c01.jpg scan_box=580,993,908,1085 size=700x196
2026-12-02 12:23:40 UTC  CROP  P06 P06_c02.jpg scan_box=797,1101,972,1188 size=700x348
2026-12-02 12:23:41 UTC  CROP  P07 P07_c01.jpg scan_box=431,1332,584,1385 size=700x242
2026-12-02 12:23:41 UTC  CROP  P08 P08_c01.jpg scan_box=481,1412,586,1474 size=700x413
2026-12-02 12:23:41 UTC  CROP  P09 P09_c01.jpg scan_box=494,1493,1196,1598 size=700x105
2026-12-02 12:23:41 UTC  CROP  P11 P11_c01.jpg scan_box=530,1807,670,1878 size=700x355
2026-12-02 12:23:41 UTC  CROP  P11 P11_c02.jpg scan_box=760,1794,982,1925 size=700x413
2026-12-02 12:23:42 UTC  CROP  P12 P12_c01.jpg scan_box=531,2025,730,2063 size=700x134 on=G05
2026-12-02 12:23:42 UTC  CROP  P13 P13_c01.jpg scan_box=869,1968,1461,2054 size=700x102 on=G05
2026-12-02 12:23:42 UTC  CROP  P14 P14_c01.jpg scan_box=988,2033,1178,2079 size=700x169 on=G05
2026-12-02 12:23:42 UTC  CROP  P15 P15_c01.jpg scan_box=647,2086,911,2148 size=700x164 on=G05
2026-12-02 12:23:43 UTC  CROP  P16 P16_c01.jpg scan_box=1118,2068,1388,2182 size=700x296
2026-12-02 12:23:43 UTC  CROP  P19 P19_c01.jpg scan_box=1243,2220,1541,2283 size=700x148
2026-12-02 12:23:43 UTC  CROP  P20 P20_c01.jpg scan_box=15,1845,455,2340 size=622x700 on=page.jpg
2026-12-02 12:23:43 UTC  CROP  P21 P21_c01.jpg scan_box=1121,1678,1660,1989 size=700x404 on=page.jpg
2026-12-02 12:24:53 UTC  CROP  P20 P20_c02.jpg scan_box=43,2124,567,2352 size=700x305 on=page.jpg
2026-12-02 12:24:54 UTC  CROP  P12 P12_c02.jpg scan_box=762,1865,1243,1983 size=700x172 on=G05
2026-12-02 12:24:54 UTC  CROP  P06 P06_c03.jpg scan_box=997,992,1377,1086 size=700x173
2026-12-02 12:25:35 UTC  READINGS  places=15 letters=30 seen_sha256=21f75ffecf8aa164ee5491dc76016edd1bf2650873f1c3a1a3534c211ddbd69d
2026-12-02 12:29:08 UTC  APPLY  places=15 changed=4 page_sha256=77de7fc9c9f51eec1e0af6c00fc40f4d2628676c08e75fafeae01e9957ec6954 answers_sha256=51b6f201ad319425deab530fe9fe837e1a88db3b13feea0b98d1ca0090a586c1 unknown_commands=0
2026-12-02 12:29:08 UTC  DONE  all conditions hold
2026-12-02 13:06:23 UTC  DONE  all conditions hold
```
