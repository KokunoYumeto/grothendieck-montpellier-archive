# How the run worked: Q157x5a_12_157-5_587

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_12_157-5_587

Page: cote 157-5, scan 587. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:41:07 UTC  PLACES  places=16 pictures=3 his=0 placed_by_map=21
2026-12-03 15:42:06 UTC  CROP  P01 P01_c01.jpg scan_box=1149,12,1434,95 size=700x204
2026-12-03 15:42:06 UTC  CROP  P02 P02_c01.jpg scan_box=208,228,759,311 size=700x105
2026-12-03 15:42:07 UTC  CROP  P03 P03_c01.jpg scan_box=932,330,1409,462 size=700x194
2026-12-03 15:42:07 UTC  CROP  P04 P04_c01.jpg scan_box=1425,316,1664,419 size=700x302
2026-12-03 15:42:07 UTC  CROP  P05 P05_c01.jpg scan_box=917,444,1014,522 size=700x563
2026-12-03 15:42:07 UTC  CROP  P06 P06_c01.jpg scan_box=1366,415,1594,503 size=700x270
2026-12-03 15:42:07 UTC  CROP  P07 P07_c01.jpg scan_box=1363,470,1654,538 size=700x164
2026-12-03 15:42:08 UTC  CROP  P08 P08_c01.jpg scan_box=364,535,538,656 size=700x487
2026-12-03 15:42:08 UTC  CROP  P10 P10_c01.jpg scan_box=985,570,1614,679 size=700x121
2026-12-03 15:42:08 UTC  CROP  P11 P11_c01.jpg scan_box=208,819,383,961 size=700x568
2026-12-03 15:42:09 UTC  CROP  P13 P13_c01.jpg scan_box=1090,933,1225,1043 size=700x570
2026-12-03 15:42:09 UTC  CROP  P14 P14_c01.jpg scan_box=1249,920,1482,1041 size=700x364
2026-12-03 15:42:09 UTC  CROP  P16 P16_c01.jpg scan_box=245,1252,532,1403 size=700x368
2026-12-03 15:42:09 UTC  CROP  P17 P17_c01.jpg scan_box=836,1203,1119,1329 size=700x312
2026-12-03 15:42:10 UTC  CROP  P18 P18_c01.jpg scan_box=982,1491,1348,1588 size=700x186
2026-12-03 15:42:10 UTC  CROP  P21 P21_c01.jpg scan_box=1131,1646,1624,1779 size=700x189
2026-12-03 15:43:42 UTC  READINGS  places=16 letters=16 seen_sha256=086833c2ac6d423ac9f28552eccc7ef5ebda784be28395adbd5ab5cccc6c4a1b
2026-12-03 15:45:16 UTC  CROP  P07 P07_c02.jpg scan_box=1115,467,1460,545 size=700x158
2026-12-03 15:45:16 UTC  CROP  X01 X01_c01.jpg scan_box=583,1098,751,1207 size=700x454 on=G02
2026-12-03 15:47:14 UTC  APPLY  places=16 changed=14 page_sha256=3614aa5a94ed53a20a0f7579d86780946d810cf6bda80ba002a18a6849401fa5 answers_sha256=aa0bfdf3fb5ed7b52e00786c27ecc90d2a5bcdaea08e8e7f7b98302ecb74f364 unknown_commands=0
2026-12-03 15:47:14 UTC  DONE  all conditions hold
2026-12-03 16:00:43 UTC  DONE  all conditions hold
```
