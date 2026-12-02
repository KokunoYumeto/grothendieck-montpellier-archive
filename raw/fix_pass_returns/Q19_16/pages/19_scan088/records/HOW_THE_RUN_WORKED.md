# How the run worked: Q19_16_19_088

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_16_19_088

Page: cote 19, scan 88. Written by tools/done.py from out/progress.log, 2026-12-02 11:58:40 UTC.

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
| a letter | 1 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:20:43 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=17
2026-12-02 11:21:52 UTC  CROP  P01 P01_c01.jpg scan_box=505,18,561,84 size=594x700
2026-12-02 11:21:53 UTC  CROP  P05 P05_c01.jpg scan_box=960,145,1039,217 size=700x638
2026-12-02 11:21:53 UTC  CROP  P06 P06_c01.jpg scan_box=544,240,870,400 size=700x344
2026-12-02 11:21:53 UTC  CROP  P08 P08_c01.jpg scan_box=1011,417,1144,513 size=700x505
2026-12-02 11:21:54 UTC  CROP  P09 P09_c01.jpg scan_box=510,565,734,653 size=700x275
2026-12-02 11:21:54 UTC  CROP  P11 P11_c01.jpg scan_box=1193,512,1539,601 size=700x180
2026-12-02 11:21:55 UTC  CROP  P12 P12_c01.jpg scan_box=1516,574,1627,679 size=700x662
2026-12-02 11:21:55 UTC  CROP  P13 P13_c01.jpg scan_box=495,772,665,871 size=700x408
2026-12-02 11:21:55 UTC  CROP  P14 P14_c01.jpg scan_box=511,1036,617,1153 size=634x700
2026-12-02 11:21:56 UTC  CROP  P14 P14_c02.jpg scan_box=862,997,1196,1207 size=700x440
2026-12-02 11:21:56 UTC  CROP  P15 P15_c01.jpg scan_box=588,1335,800,1455 size=700x396
2026-12-02 11:21:56 UTC  CROP  P16 P16_c01.jpg scan_box=1188,1501,1562,1574 size=700x137
2026-12-02 11:21:57 UTC  CROP  P17 P17_c01.jpg scan_box=453,1961,837,2065 size=700x190
2026-12-02 11:21:57 UTC  CROP  P19 P19_c01.jpg scan_box=966,2012,1651,2132 size=700x123 on=G05
2026-12-02 11:23:01 UTC  READINGS  places=13 letters=24 seen_sha256=83570cafb1b1d03baeb1eb5936d2a6bcd7ee69d6964712987c5df1ba5f8960a2
2026-12-02 11:24:16 UTC  CROP  P13 P13_c02.jpg scan_box=1140,743,1437,847 size=700x245 on=G03
2026-12-02 11:24:17 UTC  CROP  P16 P16_c02.jpg scan_box=834,1499,988,1577 size=700x355
2026-12-02 11:26:35 UTC  APPLY  places=13 changed=12 page_sha256=9b6a4bc8657a26c7e7a70cd3017318fb22bcabf64092ea7a2b58f0e2330f358f answers_sha256=4b58e3dd857204e3c71e96b0b0a1797bc9c02e73cc41f2533447f2d251b1c755 unknown_commands=0
2026-12-02 11:26:35 UTC  DONE  all conditions hold
2026-12-02 11:27:39 UTC  APPLY  places=13 changed=12 page_sha256=9b6a4bc8657a26c7e7a70cd3017318fb22bcabf64092ea7a2b58f0e2330f358f answers_sha256=765f48be5b23254a9cb446655ef08500fad57a70f4e98cd588fe68ddbd41f277 unknown_commands=0
2026-12-02 11:27:39 UTC  DONE  all conditions hold
2026-12-02 11:58:40 UTC  DONE  all conditions hold
```
