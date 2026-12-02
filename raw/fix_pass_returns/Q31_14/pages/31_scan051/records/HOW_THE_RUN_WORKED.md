# How the run worked: Q31_14_31_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_14_31_051

Page: cote 31, scan 51. Written by tools/done.py from out/progress.log, 2026-12-02 08:58:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 15 |
| low | 7 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:38:51 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=29
2026-12-02 08:42:33 UTC  CROP  P02 P02_c01.jpg scan_box=352,227,473,309 size=700x474
2026-12-02 08:42:33 UTC  CROP  P04 P04_c01.jpg scan_box=453,294,764,373 size=700x178
2026-12-02 08:42:33 UTC  CROP  P05 P05_c01.jpg scan_box=976,384,1289,486 size=700x228
2026-12-02 08:42:33 UTC  CROP  P07 P07_c01.jpg scan_box=1231,385,1404,472 size=700x352
2026-12-02 08:42:33 UTC  CROP  P08 P08_c01.jpg scan_box=516,483,695,556 size=700x285
2026-12-02 08:42:34 UTC  CROP  P10 P10_c01.jpg scan_box=489,538,754,641 size=700x272
2026-12-02 08:42:34 UTC  CROP  P11 P11_c01.jpg scan_box=870,514,1269,630 size=700x204
2026-12-02 08:42:34 UTC  CROP  P13 P13_c01.jpg scan_box=731,731,803,814 size=607x700
2026-12-02 08:42:34 UTC  CROP  P14 P14_c01.jpg scan_box=811,720,980,810 size=700x373
2026-12-02 08:42:34 UTC  CROP  P15 P15_c01.jpg scan_box=193,824,410,930 size=700x342
2026-12-02 08:42:34 UTC  CROP  P16 P16_c01.jpg scan_box=410,846,539,906 size=700x326
2026-12-02 08:42:35 UTC  CROP  P18 P18_c01.jpg scan_box=428,901,569,988 size=700x432
2026-12-02 08:42:35 UTC  CROP  P19 P19_c01.jpg scan_box=324,1057,723,1156 size=700x174
2026-12-02 08:42:35 UTC  CROP  P19 P19_c02.jpg scan_box=717,1055,1211,1160 size=700x149
2026-12-02 08:42:35 UTC  CROP  P20 P20_c01.jpg scan_box=485,1175,684,1270 size=700x334
2026-12-02 08:42:35 UTC  CROP  P21 P21_c01.jpg scan_box=1394,1236,1685,1330 size=700x226
2026-12-02 08:42:35 UTC  CROP  P22 P22_c01.jpg scan_box=1246,1299,1714,1410 size=700x166
2026-12-02 08:42:35 UTC  CROP  P23 P23_c01.jpg scan_box=767,1517,1076,1612 size=700x215
2026-12-02 08:42:35 UTC  CROP  P24 P24_c01.jpg scan_box=388,1652,639,1729 size=700x215
2026-12-02 08:42:36 UTC  CROP  P25 P25_c01.jpg scan_box=1276,1685,1644,1776 size=700x173
2026-12-02 08:42:36 UTC  CROP  P28 P28_c01.jpg scan_box=277,1835,669,1916 size=700x145
2026-12-02 08:42:36 UTC  CROP  P29 P29_c01.jpg scan_box=1180,1848,1424,1952 size=700x298
2026-12-02 08:42:36 UTC  CROP  P29 P29_c02.jpg scan_box=1418,1843,1712,1936 size=700x221
2026-12-02 08:42:36 UTC  CROP  P30 P30_c01.jpg scan_box=25,1059,408,1233 size=700x318 on=G04
2026-12-02 08:46:46 UTC  READINGS  places=23 letters=45 seen_sha256=852da4a43c7df38b6b4031935e1f780b8a956564a0e2ff3a7884c2ad0ec18816
2026-12-02 08:48:37 UTC  CROP  P04 P04_c02.jpg scan_box=548,303,625,369 size=700x600
2026-12-02 08:48:37 UTC  CROP  X01 X01_c01.jpg scan_box=484,408,977,494 size=700x122 on=G02
2026-12-02 08:52:54 UTC  CROP  X02 X02_c01.jpg scan_box=1249,976,1445,1058 size=700x293 on=G04
2026-12-02 08:56:16 UTC  APPLY  places=23 changed=13 page_sha256=3b213d6b14c76d320aa256460b59fdaa9d0fa7d2234a702a9cecc0a20b33c532 answers_sha256=4b8c016777fb38000b65f8b84356a51cc53ed01d4ebbc6bd629c5735b65e0130 unknown_commands=0
2026-12-02 08:56:16 UTC  DONE  all conditions hold
2026-12-02 08:58:13 UTC  DONE  all conditions hold
```
