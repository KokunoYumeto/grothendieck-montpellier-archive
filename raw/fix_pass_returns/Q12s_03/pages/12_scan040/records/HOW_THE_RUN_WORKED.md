# How the run worked: Q12s_03_12_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_03_12_040

Page: cote 12, scan 40. Written by tools/done.py from out/progress.log, 2026-12-02 16:01:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 1 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: P02 (none (G01 x1.00)).

## The log

```
2026-12-02 15:54:34 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=10
2026-12-02 15:56:05 UTC  CROP  P01 P01_c01.jpg scan_box=580,70,805,156 size=700x268
2026-12-02 15:56:05 UTC  CROP  P01 P01_c02.jpg scan_box=1138,63,1511,229 size=700x312
2026-12-02 15:56:06 UTC  CROP  P03 P03_c01.jpg scan_box=559,356,667,454 size=700x635
2026-12-02 15:56:06 UTC  CROP  P03 P03_c02.jpg scan_box=999,355,1176,443 size=700x348
2026-12-02 15:56:06 UTC  CROP  P04 P04_c01.jpg scan_box=1121,599,1393,718 size=700x306
2026-12-02 15:56:07 UTC  CROP  P04 P04_c02.jpg scan_box=1385,592,1601,712 size=700x389
2026-12-02 15:56:07 UTC  CROP  P05 P05_c01.jpg scan_box=442,978,536,1062 size=700x626
2026-12-02 15:56:08 UTC  CROP  P05 P05_c02.jpg scan_box=1222,932,1659,1008 size=700x122
2026-12-02 15:56:08 UTC  CROP  P06 P06_c01.jpg scan_box=1031,1179,1334,1275 size=700x222
2026-12-02 15:56:09 UTC  CROP  P10 P10_c01.jpg scan_box=1064,1980,1234,2082 size=700x420
2026-12-02 15:56:09 UTC  CROP  P10 P10_c02.jpg scan_box=1360,1891,1617,1988 size=700x264
2026-12-02 15:56:10 UTC  CROP  P11 P11_c01.jpg scan_box=19,411,289,701 size=652x700
2026-12-02 15:56:10 UTC  CROP  P13 P13_c01.jpg scan_box=1495,335,1667,571 size=510x700
2026-12-02 15:57:23 UTC  CROP  P03 P03_c03.jpg scan_box=1387,324,1605,522 size=700x636
2026-12-02 15:57:23 UTC  CROP  P05 P05_c03.jpg scan_box=1212,1045,1677,1148 size=700x155
2026-12-02 15:58:22 UTC  READINGS  places=10 letters=12 seen_sha256=99034a225d9760c559c397ac3f5079456cbbac33b8a38f2b5eed51d1e49b7a98
2026-12-02 16:01:59 UTC  APPLY  places=10 changed=7 page_sha256=cadacbb39005f1c71d22c2e00d20ac4ed36a892b30201dbc87c5af6afe9e1d58 answers_sha256=bad7ca8050504b656871142d6fd5e98e206e7927e6e33df1eb1b77c21e669fcb unknown_commands=0
2026-12-02 16:01:59 UTC  DONE  all conditions hold
```
