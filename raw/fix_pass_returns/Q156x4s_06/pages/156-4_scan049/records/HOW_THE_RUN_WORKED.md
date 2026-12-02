# How the run worked: Q156x4s_06_156-4_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_06_156-4_049

Page: cote 156-4, scan 49. Written by tools/done.py from out/progress.log, 2026-12-02 15:42:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 8 |
| low | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:35:20 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=21
2026-12-02 15:36:33 UTC  CROP  P01 P01_c01.jpg scan_box=702,96,975,209 size=700x290
2026-12-02 15:36:34 UTC  CROP  P03 P03_c01.jpg scan_box=320,564,836,648 size=700x114
2026-12-02 15:36:34 UTC  CROP  P05 P05_c01.jpg scan_box=871,620,1031,709 size=700x389
2026-12-02 15:36:34 UTC  CROP  P06 P06_c01.jpg scan_box=756,684,1407,836 size=700x163
2026-12-02 15:36:34 UTC  CROP  P08 P08_c01.jpg scan_box=1112,849,1255,929 size=700x392
2026-12-02 15:36:34 UTC  CROP  P09 P09_c01.jpg scan_box=338,958,453,1063 size=700x639
2026-12-02 15:36:35 UTC  CROP  P12 P12_c01.jpg scan_box=1365,933,1451,1026 size=647x700
2026-12-02 15:36:35 UTC  CROP  P13 P13_c01.jpg scan_box=926,1071,1086,1140 size=700x302
2026-12-02 15:36:35 UTC  CROP  P14 P14_c01.jpg scan_box=1303,1083,1586,1145 size=700x153
2026-12-02 15:36:35 UTC  CROP  P16 P16_c01.jpg scan_box=918,1169,1259,1333 size=700x337
2026-12-02 15:36:35 UTC  CROP  P17 P17_c01.jpg scan_box=1313,1818,1487,1913 size=700x382
2026-12-02 15:36:36 UTC  CROP  P18 P18_c01.jpg scan_box=260,1985,395,2084 size=700x513
2026-12-02 15:36:36 UTC  CROP  P23 P23_c01.jpg scan_box=11,1845,583,2352 size=700x620 on=page.jpg
2026-12-02 15:37:56 UTC  READINGS  places=13 letters=13 seen_sha256=7f2d44d6140e59782d6da2a1ac2d90904e886cc7a23b81f45bd7ac3be36c6259
2026-12-02 15:39:14 UTC  CROP  P01 P01_c02.jpg scan_box=974,311,1291,421 size=700x243
2026-12-02 15:40:23 UTC  CROP  X01 X01_c01.jpg scan_box=770,2082,987,2156 size=700x239 on=G04
2026-12-02 15:42:01 UTC  APPLY  places=13 changed=8 page_sha256=038b7d4706c2894d230d011434c3516a1bed981c3727fa352c25238a53887add answers_sha256=15412ecb5d557d4117ec0e69577e0ab662311017a0a76a2e968756df8e3b69b2 unknown_commands=0
2026-12-02 15:42:01 UTC  DONE  all conditions hold
```
