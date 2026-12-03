# How the run worked: Q157x1_17_157-1_084

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_17_157-1_084

Page: cote 157-1, scan 84. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:27:56 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=27
2026-12-03 15:29:12 UTC  CROP  P01 P01_c01.jpg scan_box=1150,176,1350,272 size=700x336
2026-12-03 15:29:12 UTC  CROP  P02 P02_c01.jpg scan_box=400,300,719,398 size=700x215
2026-12-03 15:29:12 UTC  CROP  P03 P03_c01.jpg scan_box=547,407,992,671 size=700x415
2026-12-03 15:29:13 UTC  CROP  P06 P06_c01.jpg scan_box=450,977,629,1129 size=700x594
2026-12-03 15:29:13 UTC  CROP  P08 P08_c01.jpg scan_box=1006,1095,1128,1174 size=700x453
2026-12-03 15:29:13 UTC  CROP  P09 P09_c01.jpg scan_box=1378,1072,1505,1159 size=700x480
2026-12-03 15:29:13 UTC  CROP  P14 P14_c01.jpg scan_box=264,1460,1034,1615 size=700x141
2026-12-03 15:29:14 UTC  CROP  P16 P16_c01.jpg scan_box=248,1916,407,1988 size=700x317
2026-12-03 15:29:14 UTC  CROP  P18 P18_c01.jpg scan_box=1022,1760,1571,1902 size=700x181
2026-12-03 15:29:15 UTC  CROP  P19 P19_c01.jpg scan_box=1303,1743,1493,1830 size=700x321
2026-12-03 15:29:15 UTC  CROP  P20 P20_c01.jpg scan_box=1451,1666,1679,1857 size=700x586
2026-12-03 15:29:15 UTC  CROP  P21 P21_c01.jpg scan_box=1299,1875,1676,2041 size=700x308
2026-12-03 15:29:15 UTC  CROP  P21 P21_c02.jpg scan_box=963,1907,1331,2030 size=700x234
2026-12-03 15:29:16 UTC  CROP  P23 P23_c01.jpg scan_box=716,2124,855,2212 size=700x443
2026-12-03 15:29:16 UTC  CROP  P24 P24_c01.jpg scan_box=1421,2072,1586,2193 size=700x513
2026-12-03 15:29:16 UTC  CROP  P27 P27_c01.jpg scan_box=946,2180,1338,2307 size=700x227
2026-12-03 15:31:08 UTC  CROP  P03 P03_c02.jpg scan_box=690,441,792,513 size=700x494
2026-12-03 15:31:08 UTC  CROP  P27 P27_c02.jpg scan_box=1095,2083,1237,2275 size=518x700
2026-12-03 15:31:45 UTC  READINGS  places=15 letters=15 seen_sha256=68894da24702c5b0c267ce858c1211efe894ed4baa6dc282e87a659f7fdd2349
2026-12-03 15:34:23 UTC  APPLY  places=15 changed=9 page_sha256=a9b04664e446fc50d77acfb4ae680d043d46660f44d87c2bcd1f7a046efae4e7 answers_sha256=6a332b258e51731168d0bcd916231d11e114cf28c7a623e4b9064b51b232e784 unknown_commands=0
2026-12-03 15:34:24 UTC  DONE  all conditions hold
2026-12-03 15:45:13 UTC  APPLY  places=15 changed=9 page_sha256=30952d7c1adc187d3988f501aaf7e22d30722ba5b24b573bebd0264b7018bfa1 answers_sha256=f69976ba63c70a065929da2404cc718faf14a09c9ecdce6ff9910f331a51fb7d unknown_commands=0
2026-12-03 15:45:13 UTC  DONE  all conditions hold
2026-12-03 15:57:35 UTC  DONE  all conditions hold
```
