# How the run worked: P83_01_83_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P83_01_83_004

Page: cote 83, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 08:37:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:41:57 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=16
2026-12-01 18:42:23 UTC  CROP  P01 P01_c01.jpg scan_box=585,53,785,194 size=700x494
2026-12-01 18:42:23 UTC  CROP  P02 P02_c01.jpg scan_box=528,249,793,433 size=700x486
2026-12-01 18:42:24 UTC  CROP  P02 P02_c02.jpg scan_box=864,240,1362,340 size=700x141
2026-12-01 18:42:25 UTC  CROP  P03 P03_c01.jpg scan_box=255,517,425,597 size=700x329
2026-12-01 18:42:26 UTC  CROP  P04 P04_c01.jpg scan_box=504,497,977,664 size=700x247
2026-12-01 18:42:27 UTC  CROP  P04 P04_c02.jpg scan_box=283,737,602,841 size=700x228
2026-12-01 18:42:28 UTC  CROP  P06 P06_c01.jpg scan_box=789,1027,1191,1085 size=700x101
2026-12-01 18:42:28 UTC  CROP  P07 P07_c01.jpg scan_box=697,1107,1213,1278 size=700x232
2026-12-01 18:42:29 UTC  CROP  P08 P08_c01.jpg scan_box=1227,1070,1494,1234 size=700x430
2026-12-01 18:42:29 UTC  CROP  P09 P09_c01.jpg scan_box=1166,1321,1371,1400 size=700x270
2026-12-01 18:42:29 UTC  CROP  P10 P10_c01.jpg scan_box=626,1394,1136,1537 size=700x196
2026-12-01 18:42:30 UTC  CROP  P11 P11_c01.jpg scan_box=1122,1470,1508,1578 size=700x196
2026-12-01 18:42:30 UTC  CROP  P13 P13_c01.jpg scan_box=549,1709,1077,1801 size=700x122
2026-12-01 18:42:32 UTC  CROP  P14 P14_c01.jpg scan_box=568,1828,1130,1947 size=700x148
2026-12-01 18:42:32 UTC  CROP  P15 P15_c01.jpg scan_box=214,2035,429,2118 size=700x270
2026-12-01 18:42:33 UTC  CROP  P15 P15_c02.jpg scan_box=597,1957,749,2088 size=700x603
2026-12-01 18:42:33 UTC  CROP  P16 P16_c01.jpg scan_box=792,2113,1215,2193 size=700x132
2026-12-01 18:42:34 UTC  CROP  P16 P16_c02.jpg scan_box=1283,1998,1626,2174 size=700x359 on=page.jpg
2026-12-01 18:43:02 UTC  CROP  P09 P09_c02.jpg scan_box=161,1401,462,1535 size=700x312 on=G03
2026-12-02 07:58:26 UTC  READINGS  places=14 letters=28 seen_sha256=9bbae9e1f5febb8d8219e97a181af17e5f4122dcdad70c7717e4fafbaeacd229
2026-12-02 08:00:56 UTC  APPLY  places=14 changed=8 page_sha256=3c71acc8ac285a7ac7b51d8fb981f6b30aa03ce2c2cf1177f93c0e86ffb0e7f1 answers_sha256=aa69fbe381bfb063640a0b929e364cc988a728387e08b3e0428d9c7ae7a01d93 unknown_commands=0
2026-12-02 08:00:56 UTC  DONE  all conditions hold
2026-12-02 08:36:41 UTC  APPLY  places=14 changed=8 page_sha256=3c71acc8ac285a7ac7b51d8fb981f6b30aa03ce2c2cf1177f93c0e86ffb0e7f1 answers_sha256=b51fe643b77ffb474c448d441fe66711c97035e1bec3f42c5f679847aa6ac480 unknown_commands=0
2026-12-02 08:36:41 UTC  DONE  all conditions hold
2026-12-02 08:37:47 UTC  DONE  all conditions hold
```
