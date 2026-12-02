# How the run worked: Q161x1_01_161-1_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x1_01_161-1_006

Page: cote 161-1, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 18 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:41:06 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=36
2026-12-02 08:42:01 UTC  CROP  P01 P01_c01.jpg scan_box=890,78,1067,144 size=700x261
2026-12-02 08:42:01 UTC  CROP  P03 P03_c01.jpg scan_box=390,127,789,229 size=700x179
2026-12-02 08:42:01 UTC  CROP  P04 P04_c01.jpg scan_box=947,216,1299,284 size=700x135
2026-12-02 08:42:02 UTC  CROP  P04 P04_c02.jpg scan_box=811,422,1261,521 size=700x154
2026-12-02 08:42:02 UTC  CROP  P06 P06_c01.jpg scan_box=613,592,757,681 size=700x433
2026-12-02 08:42:02 UTC  CROP  P07 P07_c01.jpg scan_box=678,620,932,683 size=700x174
2026-12-02 08:42:02 UTC  CROP  P08 P08_c01.jpg scan_box=343,679,741,746 size=700x118
2026-12-02 08:42:02 UTC  CROP  P09 P09_c01.jpg scan_box=668,676,885,747 size=700x229
2026-12-02 08:42:02 UTC  CROP  P10 P10_c01.jpg scan_box=384,747,1290,812 size=700x50
2026-12-02 08:42:03 UTC  CROP  P12 P12_c01.jpg scan_box=965,768,1165,846 size=700x273
2026-12-02 08:42:03 UTC  CROP  P13 P13_c01.jpg scan_box=342,853,434,924 size=700x540
2026-12-02 08:42:03 UTC  CROP  P15 P15_c01.jpg scan_box=960,836,1155,897 size=700x219
2026-12-02 08:42:03 UTC  CROP  P16 P16_c01.jpg scan_box=849,893,1166,970 size=700x170
2026-12-02 08:42:03 UTC  CROP  P18 P18_c01.jpg scan_box=424,970,1015,1069 size=700x117
2026-12-02 08:42:03 UTC  CROP  P20 P20_c01.jpg scan_box=854,1036,1184,1118 size=700x174
2026-12-02 08:42:04 UTC  CROP  P23 P23_c01.jpg scan_box=249,1255,484,1376 size=700x360
2026-12-02 08:42:04 UTC  CROP  P24 P24_c01.jpg scan_box=345,1368,494,1433 size=700x305
2026-12-02 08:42:04 UTC  CROP  P25 P25_c01.jpg scan_box=1357,1288,1664,1372 size=700x192
2026-12-02 08:42:04 UTC  CROP  P27 P27_c01.jpg scan_box=512,1477,710,1567 size=700x318
2026-12-02 08:42:04 UTC  CROP  P28 P28_c01.jpg scan_box=1199,1389,1316,1529 size=585x700
2026-12-02 08:42:04 UTC  CROP  P30 P30_c01.jpg scan_box=960,1486,1214,1576 size=700x248
2026-12-02 08:42:05 UTC  CROP  P31 P31_c01.jpg scan_box=397,1611,518,1713 size=700x590
2026-12-02 08:42:05 UTC  CROP  P34 P34_c01.jpg scan_box=769,1633,974,1730 size=700x331
2026-12-02 08:42:05 UTC  CROP  P35 P35_c01.jpg scan_box=566,1713,808,1788 size=700x217
2026-12-02 08:43:43 UTC  READINGS  places=23 letters=46 seen_sha256=92baf6086b7ad17b54a5cd52eead96b33cfc39095da64eda097741a580594aec
2026-12-02 08:44:49 UTC  CROP  X01 X01_c01.jpg scan_box=1520,82,1668,138 size=700x265 on=G01
2026-12-02 08:44:49 UTC  CROP  P18 P18_c02.jpg scan_box=978,938,1688,1030 size=700x91
2026-12-02 08:46:10 UTC  APPLY  places=23 changed=10 page_sha256=6d0212227bfeccf362ddb5cdc2def9b0d1fec943009a036c298acad28e3cd261 answers_sha256=6ac397a75d4f7ba7e264dc04d8b1b6d8cf1ebd72aa66f09c3fd1b9be931efa93 unknown_commands=0
2026-12-02 08:46:10 UTC  DONE  all conditions hold
2026-12-02 09:01:12 UTC  DONE  all conditions hold
```
