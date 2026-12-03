# How the run worked: Q46_08_46_095

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_08_46_095

Page: cote 46, scan 95. Written by tools/done.py from out/progress.log, 2026-12-03 15:37:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:26:39 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=16
2026-12-03 15:28:17 UTC  CROP  P01 P01_c01.jpg scan_box=231,103,501,191 size=700x228
2026-12-03 15:28:18 UTC  CROP  P03 P03_c01.jpg scan_box=1043,122,1229,190 size=700x256
2026-12-03 15:28:18 UTC  CROP  P05 P05_c01.jpg scan_box=656,425,961,522 size=700x223
2026-12-03 15:28:18 UTC  CROP  P05 P05_c02.jpg scan_box=949,424,1254,545 size=700x278
2026-12-03 15:28:19 UTC  CROP  P06 P06_c01.jpg scan_box=1070,542,1276,624 size=700x279
2026-12-03 15:28:19 UTC  CROP  P07 P07_c01.jpg scan_box=1235,638,1400,714 size=700x322
2026-12-03 15:28:20 UTC  CROP  P09 P09_c01.jpg scan_box=642,726,735,802 size=700x572
2026-12-03 15:28:20 UTC  CROP  P11 P11_c01.jpg scan_box=1420,860,1569,923 size=700x296
2026-12-03 15:28:20 UTC  CROP  P13 P13_c01.jpg scan_box=734,997,792,1088 size=446x700
2026-12-03 15:28:21 UTC  CROP  P14 P14_c01.jpg scan_box=735,1085,961,1211 size=700x390
2026-12-03 15:28:21 UTC  CROP  P15 P15_c01.jpg scan_box=331,1213,576,1379 size=700x474 on=page.jpg
2026-12-03 15:28:21 UTC  CROP  P16 P16_c01.jpg scan_box=1067,1461,1609,1684 size=700x288
2026-12-03 15:28:21 UTC  CROP  P17 P17_c01.jpg scan_box=1194,15,1719,229 size=700x285
2026-12-03 15:30:09 UTC  CROP  P17 P17_c02.jpg scan_box=1446,42,1671,108 size=700x205 on=G01
2026-12-03 15:30:09 UTC  CROP  P05 P05_c03.jpg scan_box=832,442,907,509 size=700x625
2026-12-03 15:30:53 UTC  READINGS  places=12 letters=22 seen_sha256=5974ffdf1c62e47fe9c59c2d31db87a420deaaa282ecff8c7345cebe5ae8d07a
2026-12-03 15:32:10 UTC  CROP  X01 X01_c01.jpg scan_box=1242,1022,1451,1105 size=700x278 on=G03
2026-12-03 15:33:50 UTC  APPLY  places=12 changed=10 page_sha256=3ae828080d39af7b7a556cc92feecf070bda64bc6bfdfd2189405742c430cde3 answers_sha256=1543538b075ed720e144d5f73ee9ba571b415c8f91a3f7d42554d45208d1e9f7 unknown_commands=0
2026-12-03 15:34:58 UTC  APPLY  places=12 changed=10 page_sha256=3ae828080d39af7b7a556cc92feecf070bda64bc6bfdfd2189405742c430cde3 answers_sha256=724771fd41ab338e79d1d45f09a491f4b4a3529b48353f64d97097c9739f4052 unknown_commands=0
2026-12-03 15:34:58 UTC  DONE  all conditions hold
2026-12-03 15:37:04 UTC  DONE  all conditions hold
```
