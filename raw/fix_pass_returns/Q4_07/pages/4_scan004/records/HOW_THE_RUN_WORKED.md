# How the run worked: Q4_07_4_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q4_07_4_004

Page: cote 4, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 12:18:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:45:52 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=18
2026-12-02 11:46:53 UTC  CROP  P01 P01_c01.jpg scan_box=241,403,385,457 size=700x262
2026-12-02 11:46:54 UTC  CROP  P01 P01_c02.jpg scan_box=529,387,760,465 size=700x236
2026-12-02 11:46:54 UTC  CROP  P03 P03_c01.jpg scan_box=548,831,621,893 size=700x595
2026-12-02 11:46:54 UTC  CROP  P05 P05_c01.jpg scan_box=236,943,538,1023 size=700x185
2026-12-02 11:46:54 UTC  CROP  P05 P05_c02.jpg scan_box=1249,934,1472,989 size=700x173
2026-12-02 11:46:54 UTC  CROP  P08 P08_c01.jpg scan_box=1102,1038,1160,1095 size=700x688
2026-12-02 11:46:55 UTC  CROP  P09 P09_c01.jpg scan_box=1479,1039,1671,1093 size=700x197
2026-12-02 11:46:55 UTC  CROP  P12 P12_c01.jpg scan_box=622,1175,1106,1232 size=700x82
2026-12-02 11:46:55 UTC  CROP  P16 P16_c01.jpg scan_box=1417,1647,1669,1725 size=700x217
2026-12-02 11:46:55 UTC  CROP  P17 P17_c01.jpg scan_box=732,1752,921,1804 size=700x193
2026-12-02 11:46:55 UTC  CROP  P18 P18_c01.jpg scan_box=620,1894,772,1951 size=700x262
2026-12-02 11:47:50 UTC  READINGS  places=9 letters=16 seen_sha256=d7cdc59efe90091fdadb70bb99249291c9564ebf49f05337dd9e46f6caa7a294
2026-12-02 11:55:10 UTC  CROP  P01 P01_c03.jpg scan_box=1529,597,1667,671 size=700x375
2026-12-02 12:02:24 UTC  APPLY  places=9 changed=4 page_sha256=5c69bbcceea046dc250bea5a7657b70eccda0a6cfef3f8921379ccf6163c8c7c answers_sha256=30e631a038d202ecebe6faa7d2c2efa2d9d92220e9617d77ba42658b259f224a unknown_commands=0
2026-12-02 12:02:25 UTC  DONE  all conditions hold
2026-12-02 12:18:15 UTC  DONE  all conditions hold
```
