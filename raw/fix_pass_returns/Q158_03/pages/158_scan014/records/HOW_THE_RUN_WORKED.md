# How the run worked: Q158_03_158_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_03_158_014

Page: cote 158, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 12:44:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 11 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 9 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:47:52 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=20
2026-12-02 11:49:06 UTC  CROP  P02 P02_c01.jpg scan_box=231,301,443,419 size=700x390
2026-12-02 11:49:06 UTC  CROP  P03 P03_c01.jpg scan_box=839,312,978,419 size=700x539
2026-12-02 11:49:06 UTC  CROP  P04 P04_c01.jpg scan_box=1359,286,1618,403 size=700x316
2026-12-02 11:49:06 UTC  CROP  P05 P05_c01.jpg scan_box=954,434,1067,512 size=700x483
2026-12-02 11:49:06 UTC  CROP  P06 P06_c01.jpg scan_box=625,530,922,633 size=700x243
2026-12-02 11:49:07 UTC  CROP  P09 P09_c01.jpg scan_box=360,972,668,1101 size=700x293
2026-12-02 11:49:07 UTC  CROP  P10 P10_c01.jpg scan_box=1109,972,1284,1073 size=700x404
2026-12-02 11:49:07 UTC  CROP  P12 P12_c01.jpg scan_box=628,1463,734,1518 size=700x363
2026-12-02 11:49:07 UTC  CROP  P15 P15_c01.jpg scan_box=1424,1537,1561,1610 size=700x373
2026-12-02 11:49:07 UTC  CROP  P16 P16_c01.jpg scan_box=928,1862,1215,1956 size=700x229
2026-12-02 11:49:08 UTC  CROP  P17 P17_c01.jpg scan_box=210,2002,369,2129 size=700x559
2026-12-02 11:49:08 UTC  CROP  P19 P19_c01.jpg scan_box=725,2100,1140,2210 size=700x186
2026-12-02 11:49:08 UTC  CROP  P20 P20_c01.jpg scan_box=1561,2226,1661,2302 size=700x532
2026-12-02 11:50:50 UTC  READINGS  places=18 letters=36 seen_sha256=0c4bae119bf2ebd47470c2561bb7658dcfedf285ee97d4d0b97922b0dcf091fb
2026-12-02 11:51:54 UTC  CROP  X01 X01_c01.jpg scan_box=957,2086,1141,2217 size=700x498 on=G05
2026-12-02 11:53:26 UTC  APPLY  places=18 changed=5 page_sha256=e5446280f536520d094b4f6a348aadfdcbb34c304dcf8b174b50fd3ff1585e63 answers_sha256=6b84475c19b337c55a26de6421ceabf263fd914bc2f5aa3bc7ea7958445ee4aa unknown_commands=0
2026-12-02 11:53:26 UTC  DONE  all conditions hold
2026-12-02 12:44:41 UTC  DONE  all conditions hold
```
