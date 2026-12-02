# How the run worked: Q56_06_56_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q56_06_56_008

Page: cote 56, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 12:59:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:14:47 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=12
2026-12-02 12:16:28 UTC  CROP  P01 P01_c01.jpg scan_box=844,695,1162,739 size=700x97
2026-12-02 12:16:28 UTC  CROP  P02 P02_c01.jpg scan_box=261,869,646,947 size=700x142
2026-12-02 12:16:28 UTC  CROP  P03 P03_c01.jpg scan_box=690,871,929,942 size=700x208
2026-12-02 12:16:28 UTC  CROP  P04 P04_c01.jpg scan_box=1063,903,1150,950 size=700x378
2026-12-02 12:16:29 UTC  CROP  P06 P06_c01.jpg scan_box=1426,971,1492,1021 size=700x530
2026-12-02 12:16:29 UTC  CROP  P07 P07_c01.jpg scan_box=260,1022,496,1088 size=700x196
2026-12-02 12:16:29 UTC  CROP  P08 P08_c01.jpg scan_box=826,1023,920,1089 size=700x491
2026-12-02 12:16:29 UTC  CROP  P09 P09_c01.jpg scan_box=512,1118,668,1168 size=700x224
2026-12-02 12:16:30 UTC  CROP  P10 P10_c01.jpg scan_box=843,1115,1056,1167 size=700x171
2026-12-02 12:16:30 UTC  CROP  P11 P11_c01.jpg scan_box=258,1255,609,1307 size=700x104
2026-12-02 12:16:30 UTC  CROP  P12 P12_c01.jpg scan_box=1004,1969,1572,2063 size=700x116
2026-12-02 12:16:30 UTC  CROP  P13 P13_c01.jpg scan_box=19,1347,267,1998 size=267x700
2026-12-02 12:16:31 UTC  CROP  P13 P13_c02.jpg scan_box=19,757,267,1359 size=288x700
2026-12-02 12:17:43 UTC  READINGS  places=12 letters=23 seen_sha256=9b19c5b431abae47aebdc12b9b5d3638dad63c4ede7addc647ed9fdf754572d2
2026-12-02 12:19:02 UTC  CROP  P12 P12_c02.jpg scan_box=1036,1616,1295,1684 size=700x184
2026-12-02 12:20:26 UTC  APPLY  places=12 changed=3 page_sha256=affec34399dfa0b642f638be547a7ea0d3f1da4723a9563b7a129ae8c863d09a answers_sha256=3e52092964b7c44ab34541535b697a006a2fc472804b4006f169593e453266da unknown_commands=0
2026-12-02 12:20:27 UTC  DONE  all conditions hold
2026-12-02 12:52:04 UTC  APPLY  places=12 changed=3 page_sha256=affec34399dfa0b642f638be547a7ea0d3f1da4723a9563b7a129ae8c863d09a answers_sha256=1454ebdff8be4632a1d9cc51fa51b4247c9ca813186ead8c0898d959f70ba1d2 unknown_commands=0
2026-12-02 12:52:04 UTC  DONE  all conditions hold
2026-12-02 12:59:21 UTC  DONE  all conditions hold
```
