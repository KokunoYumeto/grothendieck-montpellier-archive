# How the run worked: Q84_01_84_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_01_84_059

Page: cote 84, scan 59. Written by tools/done.py from out/progress.log, 2026-12-02 12:04:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 5 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:38:20 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=21
2026-12-02 11:39:44 UTC  CROP  P02 P02_c01.jpg scan_box=981,112,1122,212 size=700x496
2026-12-02 11:39:44 UTC  CROP  P03 P03_c01.jpg scan_box=654,431,936,550 size=700x295
2026-12-02 11:39:44 UTC  CROP  P03 P03_c02.jpg scan_box=1116,955,1634,1027 size=700x97
2026-12-02 11:39:44 UTC  CROP  P03 P03_c03.jpg scan_box=193,388,328,703 size=300x700
2026-12-02 11:39:45 UTC  CROP  P05 P05_c01.jpg scan_box=1412,1211,1596,1274 size=700x240
2026-12-02 11:39:45 UTC  CROP  P07 P07_c01.jpg scan_box=609,1492,997,1589 size=700x175
2026-12-02 11:39:45 UTC  CROP  P08 P08_c01.jpg scan_box=557,1578,1085,1659 size=700x107
2026-12-02 11:39:45 UTC  CROP  P09 P09_c01.jpg scan_box=626,1632,854,1692 size=700x184
2026-12-02 11:39:46 UTC  CROP  P10 P10_c01.jpg scan_box=232,1778,337,1862 size=700x560
2026-12-02 11:39:46 UTC  CROP  P11 P11_c01.jpg scan_box=993,1717,1429,1817 size=700x161
2026-12-02 11:39:46 UTC  CROP  P12 P12_c01.jpg scan_box=695,1856,1196,1931 size=700x105
2026-12-02 11:39:46 UTC  CROP  P14 P14_c01.jpg scan_box=1448,1957,1651,2020 size=700x217
2026-12-02 11:39:47 UTC  CROP  P15 P15_c01.jpg scan_box=814,2097,901,2179 size=700x660
2026-12-02 11:39:47 UTC  CROP  P16 P16_c01.jpg scan_box=1047,2097,1140,2166 size=700x519
2026-12-02 11:39:47 UTC  CROP  P19 P19_c01.jpg scan_box=897,2172,1114,2251 size=700x255
2026-12-02 11:39:48 UTC  CROP  P20 P20_c01.jpg scan_box=1237,2155,1398,2237 size=700x357
2026-12-02 11:41:02 UTC  READINGS  places=15 letters=30 seen_sha256=4674a6038922eaac84e9000fe0b982facc6a8454bd2f43cb3bcb8bc00f282a19
2026-12-02 11:43:07 UTC  APPLY  places=15 changed=7 page_sha256=80a117b4f18560a5186f50cc1bfd0fb39738ab6cedd048630bd347504c954273 answers_sha256=889ed34094fc8c23984a1316d2b33f0d1dec65493d3455505db7ca857694b88d unknown_commands=0
2026-12-02 11:43:07 UTC  DONE  all conditions hold
2026-12-02 12:03:05 UTC  DONE  all conditions hold
2026-12-02 12:04:31 UTC  DONE  all conditions hold
```
