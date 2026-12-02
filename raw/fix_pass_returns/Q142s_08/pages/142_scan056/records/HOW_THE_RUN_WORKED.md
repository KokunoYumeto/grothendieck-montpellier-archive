# How the run worked: Q142s_08_142_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_08_142_056

Page: cote 142, scan 56. Written by tools/done.py from out/progress.log, 2026-12-02 15:49:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:46:03 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=13
2026-12-02 15:46:48 UTC  CROP  P02 P02_c01.jpg scan_box=1173,282,1292,362 size=700x471
2026-12-02 15:46:48 UTC  CROP  P03 P03_c01.jpg scan_box=422,535,690,650 size=700x300
2026-12-02 15:46:48 UTC  CROP  P04 P04_c01.jpg scan_box=528,792,1004,907 size=700x169
2026-12-02 15:46:49 UTC  CROP  P04 P04_c02.jpg scan_box=1004,900,1431,1009 size=700x179
2026-12-02 15:46:49 UTC  CROP  P04 P04_c03.jpg scan_box=1262,1014,1616,1130 size=700x229
2026-12-02 15:46:49 UTC  CROP  P05 P05_c01.jpg scan_box=878,1146,1236,1235 size=700x174
2026-12-02 15:46:49 UTC  CROP  P06 P06_c01.jpg scan_box=596,1298,705,1398 size=700x642
2026-12-02 15:46:49 UTC  CROP  P07 P07_c01.jpg scan_box=356,1400,1020,1516 size=700x122
2026-12-02 15:46:50 UTC  CROP  P08 P08_c01.jpg scan_box=290,1541,383,1638 size=671x700
2026-12-02 15:46:50 UTC  CROP  P09 P09_c01.jpg scan_box=634,1618,836,1717 size=700x343
2026-12-02 15:46:50 UTC  CROP  P10 P10_c01.jpg scan_box=998,1745,1110,1834 size=700x556
2026-12-02 15:46:50 UTC  CROP  P11 P11_c01.jpg scan_box=678,1956,751,2023 size=700x642
2026-12-02 15:46:50 UTC  CROP  P12 P12_c01.jpg scan_box=759,1927,921,2020 size=700x402
2026-12-02 15:46:51 UTC  CROP  P13 P13_c01.jpg scan_box=1259,1979,1476,2074 size=700x306
2026-12-02 15:46:51 UTC  CROP  P14 P14_c01.jpg scan_box=63,535,411,689 size=700x310 on=G01
2026-12-02 15:46:51 UTC  CROP  P15 P15_c01.jpg scan_box=15,688,457,1044 size=700x564
2026-12-02 15:46:51 UTC  CROP  P16 P16_c01.jpg scan_box=39,474,482,873 size=700x630 on=page.jpg
2026-12-02 15:47:53 UTC  READINGS  places=15 letters=24 seen_sha256=66bc2d9eed663ec374db0cbc20becbe47e37ae26b6016d9b7703eb330a16bf30
2026-12-02 15:49:11 UTC  APPLY  places=15 changed=6 page_sha256=9ef51281e202a5c8f90d46f316b1ac60deb060ac06772caa00e915ef5435ed63 answers_sha256=5b0ca84149d7f970094130f464d5da6708f35c8cf2228b21d181b3277db3d02b unknown_commands=0
2026-12-02 15:49:11 UTC  DONE  all conditions hold
```
