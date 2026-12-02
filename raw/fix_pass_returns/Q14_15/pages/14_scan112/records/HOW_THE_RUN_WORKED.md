# How the run worked: Q14_15_14_112

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_15_14_112

Page: cote 14, scan 112. Written by tools/done.py from out/progress.log, 2026-12-02 12:58:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:50:17 UTC  PLACES  places=12 pictures=2 his=0 placed_by_map=11
2026-12-02 12:50:55 UTC  CROP  P01 P01_c01.jpg scan_box=404,145,571,207 size=700x260
2026-12-02 12:50:55 UTC  CROP  P02 P02_c01.jpg scan_box=634,134,1102,222 size=700x132
2026-12-02 12:50:55 UTC  CROP  P03 P03_c01.jpg scan_box=283,264,818,412 size=700x194
2026-12-02 12:50:56 UTC  CROP  P04 P04_c01.jpg scan_box=432,429,773,557 size=700x263
2026-12-02 12:50:56 UTC  CROP  P05 P05_c01.jpg scan_box=437,553,1069,642 size=700x99
2026-12-02 12:50:56 UTC  CROP  P06 P06_c01.jpg scan_box=301,610,612,728 size=700x266
2026-12-02 12:50:56 UTC  CROP  P06 P06_c02.jpg scan_box=618,631,872,723 size=700x254
2026-12-02 12:50:56 UTC  CROP  P07 P07_c01.jpg scan_box=1026,633,1190,686 size=700x226
2026-12-02 12:50:57 UTC  CROP  P08 P08_c01.jpg scan_box=693,825,1165,969 size=700x214
2026-12-02 12:50:57 UTC  CROP  P09 P09_c01.jpg scan_box=1113,1001,1231,1076 size=700x445
2026-12-02 12:50:57 UTC  CROP  P10 P10_c01.jpg scan_box=1466,994,1636,1078 size=700x346
2026-12-02 12:50:57 UTC  CROP  P11 P11_c01.jpg scan_box=1166,1076,1278,1150 size=700x462
2026-12-02 12:50:57 UTC  CROP  P12 P12_c01.jpg scan_box=1573,1176,1666,1223 size=700x354
2026-12-02 12:51:45 UTC  CROP  P02 P02_c02.jpg scan_box=1150,133,1497,251 size=700x238 on=page.jpg
2026-12-02 12:51:45 UTC  CROP  P06 P06_c03.jpg scan_box=440,629,488,718 size=378x700
2026-12-02 12:51:46 UTC  CROP  P08 P08_c02.jpg scan_box=697,877,788,969 size=692x700
2026-12-02 12:52:30 UTC  READINGS  places=12 letters=23 seen_sha256=890b0d309d7c2fcb1dad6acf9e60befe1fedaae3a58af5e49f7d00aa7a5a4f77
2026-12-02 12:55:45 UTC  APPLY  places=12 changed=6 page_sha256=8d61faadb7521afe2795ea66de8c7be9622fc4b58ad9c0e1ac40a20ee90cefcf answers_sha256=02b825383a074f89a3fcb0d94f926c94f8c508dbbcfc2fa02cd4eb4c64ff1ca9 unknown_commands=0
2026-12-02 12:55:45 UTC  DONE  all conditions hold
2026-12-02 12:58:02 UTC  APPLY  places=12 changed=6 page_sha256=8d61faadb7521afe2795ea66de8c7be9622fc4b58ad9c0e1ac40a20ee90cefcf answers_sha256=6942f758e5a7fdda9beef389647a48f55865524ede3b5c0936bcef9294fdbf77 unknown_commands=0
2026-12-02 12:58:02 UTC  DONE  all conditions hold
2026-12-02 12:58:56 UTC  DONE  all conditions hold
```
