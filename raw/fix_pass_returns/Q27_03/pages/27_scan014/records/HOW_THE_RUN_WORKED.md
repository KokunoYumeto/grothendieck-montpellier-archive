# How the run worked: Q27_03_27_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q27_03_27_014

Page: cote 27, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 13:11:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 1 |
| kept, on a close-up | 8 |

Changed without a close-up: P04 (none (G01 x1.00)).

## The log

```
2026-12-02 12:27:23 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=20
2026-12-02 12:29:51 UTC  CROP  P02 P02_c01.jpg scan_box=727,115,843,203 size=700x531
2026-12-02 12:29:51 UTC  CROP  P05 P05_c01.jpg scan_box=258,301,587,391 size=700x191
2026-12-02 12:29:52 UTC  CROP  P06 P06_c01.jpg scan_box=1415,285,1652,364 size=700x233 on=G01
2026-12-02 12:29:52 UTC  CROP  P07 P07_c01.jpg scan_box=891,384,1531,449 size=700x71
2026-12-02 12:29:52 UTC  CROP  P08 P08_c01.jpg scan_box=249,674,491,819 size=700x419
2026-12-02 12:29:52 UTC  CROP  P09 P09_c01.jpg scan_box=19,466,532,602 size=700x186
2026-12-02 12:29:52 UTC  CROP  P10 P10_c01.jpg scan_box=50,979,269,1070 size=700x291
2026-12-02 12:29:53 UTC  CROP  P11 P11_c01.jpg scan_box=189,1345,605,1412 size=700x113
2026-12-02 12:29:53 UTC  CROP  P12 P12_c01.jpg scan_box=182,1619,321,1684 size=700x327 on=G05
2026-12-02 12:29:53 UTC  CROP  P13 P13_c01.jpg scan_box=1112,1240,1489,1327 size=700x162
2026-12-02 12:29:53 UTC  CROP  P14 P14_c01.jpg scan_box=1027,1535,1361,1605 size=700x147
2026-12-02 12:29:53 UTC  CROP  P15 P15_c01.jpg scan_box=1010,1621,1178,1692 size=700x296
2026-12-02 12:29:53 UTC  CROP  P17 P17_c01.jpg scan_box=466,1887,652,1965 size=700x294
2026-12-02 12:29:54 UTC  CROP  P18 P18_c01.jpg scan_box=1145,1851,1642,1961 size=700x155
2026-12-02 12:29:54 UTC  CROP  P19 P19_c01.jpg scan_box=534,2078,728,2135 size=700x206
2026-12-02 12:29:54 UTC  CROP  P20 P20_c01.jpg scan_box=1248,2071,1470,2132 size=700x192
2026-12-02 12:31:34 UTC  READINGS  places=16 letters=31 seen_sha256=14a7c5e82517936b231bf9ba8d51a8ab7bc38d410136cb40fbf972cb2aeacf51
2026-12-02 12:34:17 UTC  CROP  P09 P09_c02.jpg scan_box=45,1010,185,1069 size=700x295 on=G03
2026-12-02 12:34:17 UTC  CROP  P10 P10_c02.jpg scan_box=818,933,1229,1164 size=700x393
2026-12-02 12:34:17 UTC  CROP  P11 P11_c02.jpg scan_box=182,1422,611,1678 size=700x418 on=G05
2026-12-02 12:34:17 UTC  CROP  X01 X01_c01.jpg scan_box=176,1168,478,1258 size=700x209 on=G03
2026-12-02 12:34:18 UTC  CROP  X02 X02_c01.jpg scan_box=974,1795,1104,1861 size=700x355 on=G06
2026-12-02 12:37:49 UTC  APPLY  places=16 changed=10 page_sha256=b81389dcc08ac1a4149ae06eb9506296c02d9ecade70d653ef572be1ec4fab8c answers_sha256=d5092306e583e8f332e161df78f671ba82e2ee2264b138ecba53bbb551ea2f2c unknown_commands=0
2026-12-02 12:37:49 UTC  DONE  all conditions hold
2026-12-02 13:11:58 UTC  DONE  all conditions hold
```
