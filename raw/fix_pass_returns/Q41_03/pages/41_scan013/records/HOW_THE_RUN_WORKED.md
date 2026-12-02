# How the run worked: Q41_03_41_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q41_03_41_013

Page: cote 41, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 10:13:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 6 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 12 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:36:10 UTC  PLACES  places=19 pictures=3 his=0 placed_by_map=25
2026-12-02 09:37:31 UTC  CROP  P01 P01_c01.jpg scan_box=281,91,373,152 size=700x464 on=page.jpg
2026-12-02 09:37:31 UTC  CROP  P02 P02_c01.jpg scan_box=617,102,769,161 size=700x272
2026-12-02 09:37:32 UTC  CROP  P08 P08_c01.jpg scan_box=30,217,301,518 size=630x700 on=page.jpg
2026-12-02 09:37:32 UTC  CROP  P08 P08_c02.jpg scan_box=30,487,320,781 size=690x700 on=page.jpg
2026-12-02 09:37:32 UTC  CROP  P09 P09_c01.jpg scan_box=758,323,961,381 size=700x200
2026-12-02 09:37:32 UTC  CROP  P13 P13_c01.jpg scan_box=1301,401,1395,442 size=700x305
2026-12-02 09:37:32 UTC  CROP  P14 P14_c01.jpg scan_box=979,469,1082,530 size=700x415
2026-12-02 09:37:33 UTC  CROP  P15 P15_c01.jpg scan_box=1281,469,1423,533 size=700x315
2026-12-02 09:37:33 UTC  CROP  P16 P16_c01.jpg scan_box=348,534,553,612 size=700x266
2026-12-02 09:37:33 UTC  CROP  P17 P17_c01.jpg scan_box=684,549,862,604 size=700x216
2026-12-02 09:37:33 UTC  CROP  P19 P19_c01.jpg scan_box=1516,527,1615,615 size=700x622
2026-12-02 09:37:33 UTC  CROP  P20 P20_c01.jpg scan_box=617,815,942,896 size=700x174
2026-12-02 09:37:34 UTC  CROP  P21 P21_c01.jpg scan_box=1310,803,1673,903 size=700x193 on=page.jpg
2026-12-02 09:37:34 UTC  CROP  P22 P22_c01.jpg scan_box=1034,918,1301,990 size=700x189
2026-12-02 09:37:34 UTC  CROP  P25 P25_c01.jpg scan_box=91,1344,583,1718 size=700x532 on=page.jpg
2026-12-02 09:37:34 UTC  CROP  P25 P25_c02.jpg scan_box=175,1633,461,1714 size=700x198 on=page.jpg
2026-12-02 09:37:34 UTC  CROP  X01 X01_c01.jpg scan_box=368,257,436,298 size=700x422 on=G01
2026-12-02 09:41:34 UTC  CROP  P07 P07_c01.jpg scan_box=278,243,678,320 size=700x135 on=page.jpg
2026-12-02 09:41:34 UTC  CROP  P08 P08_c03.jpg scan_box=38,361,107,423 size=700x629 on=page.jpg
2026-12-02 09:41:34 UTC  CROP  P25 P25_c03.jpg scan_box=519,1418,602,1494 size=700x641 on=G03
2026-12-02 09:42:55 UTC  READINGS  places=19 letters=38 seen_sha256=435ba2acb91f371fdc0ca73b54a4eee29167ea20f9a5fe6ab55e1b1a09a74536
2026-12-02 09:46:18 UTC  CROP  P08 P08_c04.jpg scan_box=95,457,278,579 size=700x467 on=page.jpg
2026-12-02 09:46:18 UTC  CROP  P25 P25_c04.jpg scan_box=503,1476,568,1554 size=583x700 on=G03
2026-12-02 09:52:27 UTC  APPLY  places=19 changed=4 page_sha256=f73758935333b3441057493b0813927affacad4affe079be4054930a5c12b273 answers_sha256=ea2e04914404b26098e3ef3106d4398e6712598c85a8d11a2490547e2645144d unknown_commands=0
2026-12-02 09:52:27 UTC  DONE  all conditions hold
2026-12-02 10:13:44 UTC  DONE  all conditions hold
```
