# How the run worked: Q149s_07_149_111

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_07_149_111

Page: cote 149, scan 111. Written by tools/done.py from out/progress.log, 2026-12-02 16:03:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:57:01 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=18
2026-12-02 15:58:11 UTC  CROP  P02 P02_c01.jpg scan_box=478,428,583,527 size=700x660 on=G02
2026-12-02 15:58:12 UTC  CROP  P03 P03_c01.jpg scan_box=506,542,856,670 size=700x256
2026-12-02 15:58:12 UTC  CROP  P04 P04_c01.jpg scan_box=281,720,445,807 size=700x371
2026-12-02 15:58:12 UTC  CROP  P07 P07_c01.jpg scan_box=1014,1339,1187,1482 size=700x579
2026-12-02 15:58:12 UTC  CROP  P08 P08_c01.jpg scan_box=250,1694,370,1794 size=700x583
2026-12-02 15:58:12 UTC  CROP  P09 P09_c01.jpg scan_box=1026,1608,1266,1730 size=700x356
2026-12-02 15:58:12 UTC  CROP  P10 P10_c01.jpg scan_box=736,1707,1233,1810 size=700x145
2026-12-02 15:58:13 UTC  CROP  P11 P11_c01.jpg scan_box=1335,1750,1562,1856 size=700x327
2026-12-02 15:58:13 UTC  CROP  P12 P12_c01.jpg scan_box=246,2073,342,2143 size=700x510 on=G04
2026-12-02 15:58:13 UTC  CROP  P13 P13_c01.jpg scan_box=1402,1965,1543,2087 size=700x606
2026-12-02 15:58:13 UTC  CROP  P20 P20_c01.jpg scan_box=11,19,630,447 size=700x484 on=page.jpg
2026-12-02 15:58:13 UTC  CROP  P05 P05_c01.jpg scan_box=853,887,1067,1043 size=700x510 on=G02
2026-12-02 15:58:13 UTC  CROP  P06 P06_c01.jpg scan_box=635,1177,845,1341 size=700x547 on=G03
2026-12-02 15:59:58 UTC  CROP  P03 P03_c02.jpg scan_box=503,537,595,665 size=503x700
2026-12-02 16:00:32 UTC  READINGS  places=12 letters=21 seen_sha256=9e80619adddb70fbb4cef829247979ce33ff03b05623035bce8af803ed8beedc
2026-12-02 16:01:42 UTC  CROP  X01 X01_c01.jpg scan_box=1300,88,1443,152 size=700x313 on=G01
2026-12-02 16:03:47 UTC  APPLY  places=12 changed=2 page_sha256=2927925fe4994a52f11a6dc367b759fbfbca0204a48352189cd41b39f9e99306 answers_sha256=75251b449c116c77bf1f5bc6a41f9ac3e457d7049382c5a28a5849d98dab235a unknown_commands=0
2026-12-02 16:03:47 UTC  DONE  all conditions hold
```
