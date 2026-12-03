# How the run worked: Q157x2_42_157-2_209

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_42_157-2_209

Page: cote 157-2, scan 209. Written by tools/done.py from out/progress.log, 2026-12-03 16:07:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:34:11 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=23
2026-12-03 15:35:11 UTC  CROP  P01 P01_c01.jpg scan_box=782,72,942,187 size=700x503
2026-12-03 15:35:12 UTC  CROP  P01 P01_c02.jpg scan_box=1030,20,1316,97 size=700x188
2026-12-03 15:35:12 UTC  CROP  P05 P05_c01.jpg scan_box=901,470,1024,571 size=700x575
2026-12-03 15:35:12 UTC  CROP  P11 P11_c01.jpg scan_box=879,871,1319,1007 size=700x216
2026-12-03 15:35:13 UTC  CROP  P13 P13_c01.jpg scan_box=1324,1005,1537,1091 size=700x283
2026-12-03 15:35:13 UTC  CROP  P15 P15_c01.jpg scan_box=457,1246,688,1353 size=700x324
2026-12-03 15:35:14 UTC  CROP  P17 P17_c01.jpg scan_box=902,1457,1057,1567 size=700x497
2026-12-03 15:35:14 UTC  CROP  P20 P20_c01.jpg scan_box=535,1828,751,1924 size=700x311
2026-12-03 15:35:14 UTC  CROP  P20 P20_c02.jpg scan_box=1253,1755,1448,1861 size=700x381
2026-12-03 15:35:14 UTC  CROP  P24 P24_c01.jpg scan_box=35,1661,227,2016 size=379x700 on=page.jpg
2026-12-03 15:36:58 UTC  READINGS  places=8 letters=8 seen_sha256=0fb513f7790c4d744219a1be46ee4419747296fc573a587ea163162f075a25b4
2026-12-03 15:38:36 UTC  CROP  X01 X01_c01.jpg scan_box=1144,1278,1273,1363 size=700x461 on=G02
2026-12-03 15:38:36 UTC  CROP  X02 X02_c01.jpg scan_box=1377,1583,1536,1679 size=700x423 on=G02
2026-12-03 15:40:07 UTC  APPLY  places=8 changed=8 page_sha256=c32425e9ef38788657073c16f087791ac80f078f38aaf9eed967a2f1347fa5e4 answers_sha256=59d126a4a8ccc3145e509c77ce3c06466b1bc6f7de676694a9deca805f026376 unknown_commands=0
2026-12-03 15:40:07 UTC  DONE  all conditions hold
2026-12-03 16:07:45 UTC  DONE  all conditions hold
```
