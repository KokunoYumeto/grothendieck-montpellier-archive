# How the run worked: Q62_01_62_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_01_62_052

Page: cote 62, scan 52. Written by tools/done.py from out/progress.log, 2026-12-02 12:16:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:26:36 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=18
2026-12-02 11:27:49 UTC  CROP  P02 P02_c01.jpg scan_box=930,250,1076,309 size=700x283
2026-12-02 11:27:49 UTC  CROP  P03 P03_c01.jpg scan_box=731,330,1169,435 size=700x168
2026-12-02 11:27:49 UTC  CROP  P06 P06_c01.jpg scan_box=241,664,554,776 size=700x250
2026-12-02 11:27:49 UTC  CROP  P07 P07_c01.jpg scan_box=1101,766,1272,862 size=700x393
2026-12-02 11:27:49 UTC  CROP  P08 P08_c01.jpg scan_box=612,883,1022,970 size=700x149
2026-12-02 11:27:49 UTC  CROP  P09 P09_c01.jpg scan_box=254,1011,460,1111 size=700x340
2026-12-02 11:27:50 UTC  CROP  P10 P10_c01.jpg scan_box=592,1129,968,1224 size=700x177
2026-12-02 11:27:50 UTC  CROP  P11 P11_c01.jpg scan_box=1030,1101,1262,1195 size=700x284
2026-12-02 11:27:50 UTC  CROP  P13 P13_c01.jpg scan_box=1197,1223,1376,1290 size=700x262
2026-12-02 11:27:50 UTC  CROP  P14 P14_c01.jpg scan_box=1016,1553,1173,1637 size=700x375
2026-12-02 11:27:50 UTC  CROP  P15 P15_c01.jpg scan_box=634,1673,773,1744 size=700x358
2026-12-02 11:27:50 UTC  CROP  P16 P16_c01.jpg scan_box=520,1715,742,1835 size=700x378
2026-12-02 11:27:50 UTC  CROP  P17 P17_c01.jpg scan_box=964,1835,1054,1924 size=700x692
2026-12-02 11:29:04 UTC  READINGS  places=13 letters=25 seen_sha256=f6ce68392a243be2bb4ed0f4b9580129eec71e2ffbc1afcc62c98778a57607d4
2026-12-02 11:32:41 UTC  APPLY  places=13 changed=5 page_sha256=841dd52bb40915f194b5c7ce0373d88e413d3dbdad76a5cdaf65fbaad962a7b0 answers_sha256=76ff32fc27e339f49a7d9c79ea7d59f90c3c40602aa0644f8f86cf6fa5cd95ee unknown_commands=0
2026-12-02 11:32:42 UTC  DONE  all conditions hold
2026-12-02 12:16:22 UTC  DONE  all conditions hold
```
