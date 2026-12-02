# How the run worked: Q11_31_11_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q11_31_11_025

Page: cote 11, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 09:14:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:44:29 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=18
2026-12-02 08:45:01 UTC  CROP  P03 P03_c01.jpg scan_box=205,112,688,191 size=700x114
2026-12-02 08:45:11 UTC  CROP  P03 P03_c02.jpg scan_box=913,111,1434,175 size=700x86
2026-12-02 08:45:12 UTC  CROP  P04 P04_c01.jpg scan_box=460,199,527,274 size=625x700
2026-12-02 08:45:13 UTC  CROP  P05 P05_c01.jpg scan_box=580,293,1149,377 size=700x103 on=G02
2026-12-02 08:45:13 UTC  CROP  P06 P06_c01.jpg scan_box=919,383,1185,470 size=700x229 on=G02
2026-12-02 08:45:13 UTC  CROP  P07 P07_c01.jpg scan_box=801,496,947,574 size=700x374
2026-12-02 08:45:14 UTC  CROP  P10 P10_c01.jpg scan_box=494,588,783,783 size=700x472
2026-12-02 08:45:14 UTC  CROP  P10 P10_c02.jpg scan_box=826,631,1259,720 size=700x144
2026-12-02 08:45:14 UTC  CROP  P13 P13_c01.jpg scan_box=489,854,757,930 size=700x199
2026-12-02 08:45:14 UTC  CROP  P15 P15_c01.jpg scan_box=1342,802,1660,874 size=700x158
2026-12-02 08:45:15 UTC  CROP  P16 P16_c01.jpg scan_box=679,894,1020,987 size=700x191
2026-12-02 08:45:15 UTC  CROP  P17 P17_c01.jpg scan_box=397,1036,613,1124 size=700x285
2026-12-02 08:45:15 UTC  CROP  P18 P18_c01.jpg scan_box=1105,911,1596,1031 size=700x171
2026-12-02 08:45:15 UTC  CROP  P19 P19_c01.jpg scan_box=749,171,1218,312 size=700x210 on=G01
2026-12-02 08:45:16 UTC  CROP  P19 P19_c02.jpg scan_box=1195,148,1692,313 size=700x232 on=G01
2026-12-02 08:45:53 UTC  CROP  P10 P10_c03.jpg scan_box=1176,670,1434,765 size=700x258
2026-12-02 08:46:21 UTC  READINGS  places=13 letters=25 seen_sha256=207adc231fc76f16794f35b6eb08f497d48b6aca46f2457d1f90d7f986c97a75
2026-12-02 08:48:33 UTC  APPLY  places=13 changed=5 page_sha256=004739e11543ebc876af95f0246451cef3704596ab0745cc1314a73e0d544608 answers_sha256=fa32a97cc467517938bdd793449dc16d65b1c19e1f905009fc2fad335fb54cdb unknown_commands=0
2026-12-02 08:48:33 UTC  DONE  all conditions hold
2026-12-02 09:14:19 UTC  DONE  all conditions hold
```
