# How the run worked: Q57_22_57_114

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_22_57_114

Page: cote 57, scan 114. Written by tools/done.py from out/progress.log, 2026-12-03 16:02:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:34:59 UTC  PLACES  places=11 pictures=2 his=0 placed_by_map=13
2026-12-03 15:36:08 UTC  CROP  P01 P01_c01.jpg scan_box=444,243,563,315 size=700x424
2026-12-03 15:36:08 UTC  CROP  P04 P04_c01.jpg scan_box=1153,189,1507,262 size=700x144
2026-12-03 15:36:09 UTC  CROP  P05 P05_c01.jpg scan_box=216,312,362,392 size=700x384
2026-12-03 15:36:09 UTC  CROP  P06 P06_c01.jpg scan_box=534,363,676,438 size=700x370
2026-12-03 15:36:09 UTC  CROP  P07 P07_c01.jpg scan_box=855,371,1025,451 size=700x329
2026-12-03 15:36:09 UTC  CROP  P08 P08_c01.jpg scan_box=1529,369,1671,448 size=700x389
2026-12-03 15:36:10 UTC  CROP  P09 P09_c01.jpg scan_box=403,483,685,608 size=700x310
2026-12-03 15:36:10 UTC  CROP  P11 P11_c01.jpg scan_box=1259,606,1587,706 size=700x213
2026-12-03 15:36:10 UTC  CROP  P12 P12_c01.jpg scan_box=425,728,513,849 size=509x700
2026-12-03 15:36:11 UTC  CROP  P12 P12_c02.jpg scan_box=537,735,689,835 size=700x461
2026-12-03 15:36:11 UTC  CROP  P13 P13_c01.jpg scan_box=859,713,1220,835 size=700x237
2026-12-03 15:36:11 UTC  CROP  P14 P14_c01.jpg scan_box=15,289,480,709 size=700x632 on=page.jpg
2026-12-03 15:38:09 UTC  CROP  P14 P14_c02.jpg scan_box=41,537,415,701 size=700x307 on=page.jpg
2026-12-03 15:38:30 UTC  READINGS  places=11 letters=22 seen_sha256=7b667ad84a0815e02d49b2f183ce9345fe3d2bd66817e7ab06f7433f0b215783
2026-12-03 15:39:54 UTC  CROP  X01 X01_c01.jpg scan_box=395,297,473,371 size=700x664 on=G01
2026-12-03 15:40:41 UTC  APPLY  places=11 changed=7 page_sha256=a39b9e4890c952609dc3fd046eb0ce759d0b54dc272a60bfac34487d489e8e71 answers_sha256=525ad506d617832308ff7d5c4e8450af8e8740181fe0702b08be449c06bbdee4 unknown_commands=0
2026-12-03 15:40:41 UTC  DONE  all conditions hold
2026-12-03 16:02:36 UTC  DONE  all conditions hold
```
