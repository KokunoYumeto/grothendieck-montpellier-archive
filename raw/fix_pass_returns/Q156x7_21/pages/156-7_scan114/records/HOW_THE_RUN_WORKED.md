# How the run worked: Q156x7_21_156-7_114

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_21_156-7_114

Page: cote 156-7, scan 114. Written by tools/done.py from out/progress.log, 2026-12-03 12:29:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: X01 (none (G03 x0.88)).

## The log

```
2026-12-03 12:22:01 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=16
2026-12-03 12:22:56 UTC  CROP  P01 P01_c01.jpg scan_box=534,92,812,191 size=700x249
2026-12-03 12:22:57 UTC  CROP  P02 P02_c01.jpg scan_box=1029,90,1330,191 size=700x235
2026-12-03 12:22:57 UTC  CROP  P03 P03_c01.jpg scan_box=641,170,1133,267 size=700x138
2026-12-03 12:22:57 UTC  CROP  P03 P03_c02.jpg scan_box=562,250,1168,319 size=700x80
2026-12-03 12:22:57 UTC  CROP  P03 P03_c03.jpg scan_box=1150,171,1568,305 size=700x224
2026-12-03 12:22:57 UTC  CROP  P05 P05_c01.jpg scan_box=395,408,665,551 size=700x371
2026-12-03 12:22:57 UTC  CROP  P06 P06_c01.jpg scan_box=616,518,798,598 size=700x308
2026-12-03 12:22:58 UTC  CROP  P07 P07_c01.jpg scan_box=1062,479,1264,581 size=700x353
2026-12-03 12:22:58 UTC  CROP  P08 P08_c01.jpg scan_box=701,583,1166,671 size=700x132
2026-12-03 12:22:58 UTC  CROP  P09 P09_c01.jpg scan_box=594,678,943,791 size=700x227
2026-12-03 12:22:58 UTC  CROP  P09 P09_c02.jpg scan_box=962,643,1467,754 size=700x154
2026-12-03 12:22:58 UTC  CROP  P10 P10_c01.jpg scan_box=470,805,605,884 size=700x410
2026-12-03 12:22:58 UTC  CROP  P11 P11_c01.jpg scan_box=297,992,460,1071 size=700x339
2026-12-03 12:22:59 UTC  CROP  P13 P13_c01.jpg scan_box=1112,1030,1626,1161 size=700x178
2026-12-03 12:22:59 UTC  CROP  P14 P14_c01.jpg scan_box=846,1174,1513,1295 size=700x127
2026-12-03 12:22:59 UTC  CROP  P15 P15_c01.jpg scan_box=901,1334,1262,1431 size=700x188
2026-12-03 12:22:59 UTC  CROP  P16 P16_c01.jpg scan_box=1076,1512,1496,1603 size=700x152
2026-12-03 12:24:29 UTC  READINGS  places=14 letters=27 seen_sha256=7ef2fe1c700931903fd654b9914f8b5c3fd2fb17da49a8f1b39bf69c51a0c2c6
2026-12-03 12:27:34 UTC  APPLY  places=14 changed=11 page_sha256=3ffedbd63668c8c4e707e0e562faa6d3ea45665acdafa3b09bee839a30359634 answers_sha256=2e4cf70f0b1ba168351d493664bf2b10a5718daa1176d6532b34e9c78fdaedf1 unknown_commands=0
2026-12-03 12:27:34 UTC  DONE  all conditions hold
2026-12-03 12:29:03 UTC  DONE  all conditions hold
```
