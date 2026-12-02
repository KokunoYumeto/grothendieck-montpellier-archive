# How the run worked: Q161x1_02_161-1_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x1_02_161-1_012

Page: cote 161-1, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:36:34 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=23
2026-12-02 08:37:44 UTC  CROP  P01 P01_c01.jpg scan_box=181,37,422,124 size=700x253
2026-12-02 08:37:44 UTC  CROP  P03 P03_c01.jpg scan_box=172,123,395,217 size=700x295
2026-12-02 08:37:44 UTC  CROP  P04 P04_c01.jpg scan_box=1149,120,1285,188 size=700x350
2026-12-02 08:37:44 UTC  CROP  P07 P07_c01.jpg scan_box=671,227,787,306 size=700x477
2026-12-02 08:37:45 UTC  CROP  P08 P08_c01.jpg scan_box=645,295,974,351 size=700x119
2026-12-02 08:37:45 UTC  CROP  P10 P10_c01.jpg scan_box=598,435,1052,509 size=700x114
2026-12-02 08:37:45 UTC  CROP  P10 P10_c02.jpg scan_box=638,513,864,635 size=700x378
2026-12-02 08:37:45 UTC  CROP  P11 P11_c01.jpg scan_box=196,717,335,804 size=700x438
2026-12-02 08:37:45 UTC  CROP  P12 P12_c01.jpg scan_box=515,728,766,796 size=700x190
2026-12-02 08:37:46 UTC  CROP  P14 P14_c01.jpg scan_box=732,787,1053,868 size=700x177
2026-12-02 08:37:46 UTC  CROP  P15 P15_c01.jpg scan_box=902,776,1367,844 size=700x102
2026-12-02 08:37:46 UTC  CROP  P16 P16_c01.jpg scan_box=463,831,1057,908 size=700x91
2026-12-02 08:37:46 UTC  CROP  P17 P17_c01.jpg scan_box=1024,907,1246,975 size=700x214
2026-12-02 08:37:46 UTC  CROP  P18 P18_c01.jpg scan_box=218,994,533,1052 size=700x129
2026-12-02 08:37:47 UTC  CROP  P19 P19_c01.jpg scan_box=1143,1016,1304,1084 size=700x296
2026-12-02 08:37:47 UTC  CROP  P20 P20_c01.jpg scan_box=746,1113,930,1212 size=700x377
2026-12-02 08:37:47 UTC  CROP  P21 P21_c01.jpg scan_box=227,1283,321,1355 size=700x536
2026-12-02 08:37:47 UTC  CROP  P23 P23_c01.jpg scan_box=649,1367,858,1415 size=700x161
2026-12-02 08:37:47 UTC  CROP  P24 P24_c01.jpg scan_box=107,363,386,557 size=700x487 on=G02
2026-12-02 08:37:48 UTC  CROP  P24 P24_c02.jpg scan_box=91,451,462,732 size=700x530 on=G02
2026-12-02 08:39:57 UTC  READINGS  places=17 letters=29 seen_sha256=d9eab7402474c23f06024c313e50508a790eaae0fb673d3454a727c97b6c91e9
2026-12-02 08:42:47 UTC  APPLY  places=17 changed=10 page_sha256=c783572d57281f5e89cb41c348b838e74f24e5bdefc6f3d7cb912592876763bc answers_sha256=585a64a72a575fbda74b1b138ae5f963a396d4cf2653a48377d241114853b92c unknown_commands=0
2026-12-02 08:42:47 UTC  DONE  all conditions hold
2026-12-02 09:03:09 UTC  DONE  all conditions hold
```
