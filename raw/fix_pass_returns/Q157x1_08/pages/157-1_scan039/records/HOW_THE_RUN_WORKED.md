# How the run worked: Q157x1_08_157-1_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_08_157-1_039

Page: cote 157-1, scan 39. Written by tools/done.py from out/progress.log, 2026-12-03 15:53:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:45:27 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=25
2026-12-03 15:46:29 UTC  CROP  P05 P05_c01.jpg scan_box=1298,110,1454,191 size=700x363
2026-12-03 15:46:29 UTC  CROP  P07 P07_c01.jpg scan_box=422,490,823,600 size=700x192
2026-12-03 15:46:30 UTC  CROP  P08 P08_c01.jpg scan_box=1040,483,1232,574 size=700x332
2026-12-03 15:46:30 UTC  CROP  P10 P10_c01.jpg scan_box=1061,600,1502,757 size=700x249
2026-12-03 15:46:31 UTC  CROP  P11 P11_c01.jpg scan_box=1155,886,1545,1006 size=700x215 on=G03
2026-12-03 15:46:31 UTC  CROP  P14 P14_c01.jpg scan_box=294,1327,501,1446 size=700x402
2026-12-03 15:46:31 UTC  CROP  P16 P16_c01.jpg scan_box=1247,1357,1402,1452 size=700x429
2026-12-03 15:46:32 UTC  CROP  P17 P17_c01.jpg scan_box=663,1475,892,1619 size=700x440
2026-12-03 15:46:32 UTC  CROP  P18 P18_c01.jpg scan_box=801,1603,891,1713 size=573x700
2026-12-03 15:46:33 UTC  CROP  P21 P21_c01.jpg scan_box=374,1883,511,1984 size=700x516
2026-12-03 15:46:33 UTC  CROP  P23 P23_c01.jpg scan_box=988,1811,1185,1929 size=700x419
2026-12-03 15:46:33 UTC  CROP  P24 P24_c01.jpg scan_box=1413,1817,1495,1912 size=604x700
2026-12-03 15:46:34 UTC  CROP  P25 P25_c01.jpg scan_box=1077,2037,1420,2146 size=700x222
2026-12-03 15:46:34 UTC  CROP  P26 P26_c01.jpg scan_box=19,31,306,414 size=525x700 on=G01
2026-12-03 15:46:34 UTC  CROP  P26 P26_c02.jpg scan_box=36,227,302,720 size=378x700 on=G01
2026-12-03 15:49:22 UTC  CROP  P14 P14_c02.jpg scan_box=350,122,439,217 size=656x700 on=G01
2026-12-03 15:50:27 UTC  READINGS  places=14 letters=14 seen_sha256=93256294a52e41fdb30c8fc8ef99def7b1ff70f1ead52eb116c25df319c4e76d
2026-12-03 15:53:52 UTC  APPLY  places=14 changed=10 page_sha256=8a7bccc3d15e56c6f24545d1e76f73f7499d5aad38c3db554f9bc2a408477cd7 answers_sha256=43508d6a11b711cff91d42020d7249a84a097eac7fb15d560526255aa31b42a0 unknown_commands=0
2026-12-03 15:53:52 UTC  DONE  all conditions hold
```
