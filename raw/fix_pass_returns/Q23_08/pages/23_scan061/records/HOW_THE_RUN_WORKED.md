# How the run worked: Q23_08_23_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_08_23_061

Page: cote 23, scan 61. Written by tools/done.py from out/progress.log, 2026-12-02 11:52:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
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
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:25:08 UTC  PLACES  places=15 pictures=7 his=0 placed_by_map=26
2026-12-02 11:26:54 UTC  CROP  P01 P01_c01.jpg scan_box=547,15,1039,82 size=700x95
2026-12-02 11:26:54 UTC  CROP  P02 P02_c01.jpg scan_box=281,113,419,169 size=700x284
2026-12-02 11:26:54 UTC  CROP  P04 P04_c01.jpg scan_box=1058,518,1104,570 size=619x700
2026-12-02 11:26:55 UTC  CROP  P05 P05_c01.jpg scan_box=1091,582,1155,634 size=700x569
2026-12-02 11:26:55 UTC  CROP  P07 P07_c01.jpg scan_box=1084,697,1185,753 size=700x388
2026-12-02 11:26:55 UTC  CROP  P08 P08_c01.jpg scan_box=737,829,936,899 size=700x246
2026-12-02 11:26:55 UTC  CROP  P09 P09_c01.jpg scan_box=1418,929,1474,977 size=700x600
2026-12-02 11:26:55 UTC  CROP  P10 P10_c01.jpg scan_box=39,1248,110,1307 size=700x582
2026-12-02 11:26:55 UTC  CROP  P11 P11_c01.jpg scan_box=39,1311,111,1368 size=700x554
2026-12-02 11:26:56 UTC  CROP  P12 P12_c01.jpg scan_box=1041,1350,1148,1417 size=700x438
2026-12-02 11:26:56 UTC  CROP  P15 P15_c01.jpg scan_box=788,1610,1203,1667 size=700x96
2026-12-02 11:26:56 UTC  CROP  P19 P19_c01.jpg scan_box=1226,1828,1556,1897 size=700x146
2026-12-02 11:26:56 UTC  CROP  P25 P25_c01.jpg scan_box=1156,1952,1268,2012 size=700x375
2026-12-02 11:26:56 UTC  CROP  P26 P26_c01.jpg scan_box=411,2017,634,2083 size=700x207
2026-12-02 11:26:57 UTC  CROP  P26 P26_c02.jpg scan_box=648,2021,927,2084 size=700x158
2026-12-02 11:26:57 UTC  CROP  P27 P27_c01.jpg scan_box=7,1366,280,1603 size=700x608
2026-12-02 11:28:04 UTC  READINGS  places=15 letters=30 seen_sha256=06fd899259a2a6a9b02ea582eefadd1d7678456ec2b3487ae4cf4a9ff0858b83
2026-12-02 11:28:48 UTC  CROP  P01 P01_c02.jpg scan_box=592,15,729,51 size=700x184
2026-12-02 11:28:49 UTC  CROP  P06 P06_c01.jpg scan_box=429,646,476,695 size=671x700
2026-12-02 11:28:49 UTC  CROP  X01 X01_c01.jpg scan_box=732,1429,895,1473 size=700x189 on=G05
2026-12-02 11:30:12 UTC  APPLY  places=15 changed=3 page_sha256=2c0035a9795343a4995f2839af4d5e7998115eed1dcbb561435f5eed50617b4e answers_sha256=cc554d90a03c3b56a15eeb9de38cd7e50603bd4adc704b877180f167d7c8f3d3 unknown_commands=0
2026-12-02 11:30:12 UTC  DONE  all conditions hold
2026-12-02 11:52:34 UTC  DONE  all conditions hold
```
