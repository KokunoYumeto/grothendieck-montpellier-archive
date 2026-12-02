# How the run worked: Q91_17_91_132

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_17_91_132

Page: cote 91, scan 132. Written by tools/done.py from out/progress.log, 2026-12-02 13:01:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:37:47 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=24
2026-12-02 12:38:58 UTC  CROP  P01 P01_c01.jpg scan_box=747,58,1081,213 size=700x325 on=page.jpg
2026-12-02 12:38:59 UTC  CROP  P02 P02_c01.jpg scan_box=243,169,449,244 size=700x255
2026-12-02 12:38:59 UTC  CROP  P03 P03_c01.jpg scan_box=688,189,765,230 size=700x373
2026-12-02 12:38:59 UTC  CROP  P05 P05_c01.jpg scan_box=1170,184,1388,243 size=700x189
2026-12-02 12:38:59 UTC  CROP  P06 P06_c01.jpg scan_box=795,256,914,304 size=700x282
2026-12-02 12:39:00 UTC  CROP  P07 P07_c01.jpg scan_box=1025,224,1300,301 size=700x196
2026-12-02 12:39:00 UTC  CROP  P08 P08_c01.jpg scan_box=1316,244,1542,321 size=700x238
2026-12-02 12:39:00 UTC  CROP  P09 P09_c01.jpg scan_box=734,291,986,363 size=700x200
2026-12-02 12:39:00 UTC  CROP  P12 P12_c01.jpg scan_box=676,460,816,541 size=700x405
2026-12-02 12:39:01 UTC  CROP  P13 P13_c01.jpg scan_box=936,461,1085,524 size=700x296
2026-12-02 12:39:01 UTC  CROP  P14 P14_c01.jpg scan_box=261,554,402,640 size=700x427
2026-12-02 12:39:01 UTC  CROP  P16 P16_c01.jpg scan_box=431,650,535,734 size=700x565
2026-12-02 12:39:01 UTC  CROP  P22 P22_c01.jpg scan_box=838,1110,976,1181 size=700x360
2026-12-02 12:40:22 UTC  CROP  P09 P09_c02.jpg scan_box=510,285,651,342 size=700x283
2026-12-02 12:40:51 UTC  READINGS  places=13 letters=26 seen_sha256=dac7fa215ede8eb64fcc1428260d8a693b1a4b9ca54243ce63c6db152e2f5acf
2026-12-02 12:43:00 UTC  APPLY  places=13 changed=2 page_sha256=91fd346d76e420614b344724e04fd769451210c560755e4c1c949ca8a81fd734 answers_sha256=3d3d2850718da0b81c4f6cfa6e87b0b31c510781836e64d43dba269497c65815 unknown_commands=0
2026-12-02 12:43:00 UTC  DONE  all conditions hold
2026-12-02 12:55:08 UTC  APPLY  places=13 changed=2 page_sha256=91fd346d76e420614b344724e04fd769451210c560755e4c1c949ca8a81fd734 answers_sha256=d3e8c5c28fd1e290ae83d6bed8fc1f598823a7a4707c8938c99bee3c9cd44d5d unknown_commands=0
2026-12-02 12:55:08 UTC  DONE  all conditions hold
2026-12-02 13:01:47 UTC  DONE  all conditions hold
```
