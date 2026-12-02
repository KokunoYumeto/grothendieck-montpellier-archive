# How the run worked: Q161x4_03_161-4_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x4_03_161-4_017

Page: cote 161-4, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 09:44:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 13 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:24:27 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=28
2026-12-02 09:25:37 UTC  CROP  P01 P01_c01.jpg scan_box=891,52,1268,140 size=700x163
2026-12-02 09:25:37 UTC  CROP  P02 P02_c01.jpg scan_box=303,142,506,215 size=700x252
2026-12-02 09:25:38 UTC  CROP  P03 P03_c01.jpg scan_box=899,137,1270,218 size=700x153
2026-12-02 09:25:38 UTC  CROP  P04 P04_c01.jpg scan_box=1310,165,1657,239 size=700x149
2026-12-02 09:25:38 UTC  CROP  P06 P06_c01.jpg scan_box=953,604,1345,696 size=700x164
2026-12-02 09:25:38 UTC  CROP  P07 P07_c01.jpg scan_box=546,668,844,737 size=700x162
2026-12-02 09:25:38 UTC  CROP  P09 P09_c01.jpg scan_box=409,876,678,939 size=700x164
2026-12-02 09:25:38 UTC  CROP  P10 P10_c01.jpg scan_box=1073,878,1636,958 size=700x99
2026-12-02 09:25:39 UTC  CROP  P12 P12_c01.jpg scan_box=766,934,1216,1023 size=700x138
2026-12-02 09:25:39 UTC  CROP  P14 P14_c01.jpg scan_box=1438,970,1661,1054 size=700x264
2026-12-02 09:25:39 UTC  CROP  P16 P16_c01.jpg scan_box=616,1096,759,1163 size=700x328
2026-12-02 09:25:39 UTC  CROP  P19 P19_c01.jpg scan_box=1426,1298,1709,1385 size=700x215
2026-12-02 09:25:39 UTC  CROP  P21 P21_c01.jpg scan_box=1157,1365,1572,1431 size=700x111
2026-12-02 09:25:39 UTC  CROP  P23 P23_c01.jpg scan_box=711,1872,987,1932 size=700x152
2026-12-02 09:25:40 UTC  CROP  P25 P25_c01.jpg scan_box=585,2084,835,2166 size=700x230
2026-12-02 09:25:40 UTC  CROP  P26 P26_c01.jpg scan_box=941,2145,1229,2228 size=700x202
2026-12-02 09:25:40 UTC  CROP  P27 P27_c01.jpg scan_box=1023,2234,1150,2310 size=700x419
2026-12-02 09:25:40 UTC  CROP  P28 P28_c01.jpg scan_box=717,2312,881,2398 size=700x367
2026-12-02 09:25:40 UTC  CROP  P29 P29_c01.jpg scan_box=33,2287,315,2510 size=700x554 on=G06
2026-12-02 09:27:15 UTC  READINGS  places=21 letters=41 seen_sha256=6407d7ea0de2379c01fffc6c2d28ac87c365c8d4f0faadce5702ed8a56eeca3a
2026-12-02 09:29:04 UTC  CROP  P23 P23_c02.jpg scan_box=750,1783,920,1848 size=700x268
2026-12-02 09:29:04 UTC  CROP  P19 P19_c02.jpg scan_box=442,1375,714,1448 size=700x188 on=G04
2026-12-02 09:29:05 UTC  CROP  X01 X01_c01.jpg scan_box=585,613,772,677 size=700x240 on=G02
2026-12-02 09:30:19 UTC  APPLY  places=21 changed=6 page_sha256=439d7980f53252ba55d5bb3ca181d3668162f9b8b59027da17adee3caf4ce39d answers_sha256=800e5f502a72801b469262d297b4b0dd6dde71820ba45e9e3b56e1f9cdc045e3 unknown_commands=0
2026-12-02 09:30:19 UTC  DONE  all conditions hold
2026-12-02 09:44:13 UTC  DONE  all conditions hold
```
