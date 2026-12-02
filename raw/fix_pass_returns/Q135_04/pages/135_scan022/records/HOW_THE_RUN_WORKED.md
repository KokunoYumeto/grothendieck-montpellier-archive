# How the run worked: Q135_04_135_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_04_135_022

Page: cote 135, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 09:37:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:59:52 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=15
2026-12-02 09:01:04 UTC  CROP  P01 P01_c01.jpg scan_box=1310,54,1487,147 size=700x368
2026-12-02 09:01:04 UTC  CROP  P02 P02_c01.jpg scan_box=904,198,1287,372 size=700x318
2026-12-02 09:01:04 UTC  CROP  P02 P02_c02.jpg scan_box=941,365,1348,514 size=700x256
2026-12-02 09:01:04 UTC  CROP  P03 P03_c01.jpg scan_box=359,330,467,435 size=700x681 on=page.jpg
2026-12-02 09:01:04 UTC  CROP  P04 P04_c01.jpg scan_box=443,342,547,442 size=700x673 on=page.jpg
2026-12-02 09:01:05 UTC  CROP  P05 P05_c01.jpg scan_box=527,346,627,450 size=673x700 on=page.jpg
2026-12-02 09:01:05 UTC  CROP  P06 P06_c01.jpg scan_box=347,326,655,446 size=700x273 on=page.jpg
2026-12-02 09:01:05 UTC  CROP  P07 P07_c01.jpg scan_box=557,499,688,547 size=700x256
2026-12-02 09:01:05 UTC  CROP  P08 P08_c01.jpg scan_box=571,619,677,675 size=700x370
2026-12-02 09:01:05 UTC  CROP  P09 P09_c01.jpg scan_box=677,399,945,472 size=700x191 on=G01
2026-12-02 09:01:05 UTC  CROP  P10 P10_c01.jpg scan_box=702,600,881,670 size=700x274
2026-12-02 09:01:06 UTC  CROP  P11 P11_c01.jpg scan_box=14,563,534,997 size=700x584
2026-12-02 09:01:06 UTC  CROP  P11 P11_c02.jpg scan_box=867,511,1168,989 size=441x700
2026-12-02 09:01:06 UTC  CROP  P12 P12_c01.jpg scan_box=192,1011,510,1277 size=700x586 on=G03
2026-12-02 09:01:06 UTC  CROP  P13 P13_c01.jpg scan_box=827,1084,1616,1219 size=700x120
2026-12-02 09:01:06 UTC  CROP  P14 P14_c01.jpg scan_box=1260,1162,1644,1392 size=700x419
2026-12-02 09:01:06 UTC  CROP  P15 P15_c01.jpg scan_box=141,1534,317,1699 size=700x656
2026-12-02 09:01:07 UTC  CROP  P16 P16_c01.jpg scan_box=220,1888,529,2149 size=700x591
2026-12-02 09:01:07 UTC  CROP  P17 P17_c01.jpg scan_box=636,1862,920,2090 size=700x562
2026-12-02 09:01:07 UTC  CROP  P18 P18_c01.jpg scan_box=563,2119,964,2333 size=700x374
2026-12-02 09:01:07 UTC  CROP  P18 P18_c02.jpg scan_box=941,2108,1467,2315 size=700x275
2026-12-02 09:03:13 UTC  READINGS  places=18 letters=36 seen_sha256=e2ea5799ebac4f37029e426adb1e3b0140bd34c4b74374bc6d6553013c0ac20f
2026-12-02 09:04:57 UTC  CROP  P10 P10_c02.jpg scan_box=378,689,468,764 size=700x583 on=G02
2026-12-02 09:04:57 UTC  CROP  P15 P15_c02.jpg scan_box=450,1441,976,1562 size=700x161 on=G05
2026-12-02 09:04:58 UTC  CROP  P18 P18_c03.jpg scan_box=1008,1793,1257,1923 size=700x365 on=G05
2026-12-02 09:04:58 UTC  CROP  X01 X01_c01.jpg scan_box=527,374,623,446 size=700x525 on=page.jpg
2026-12-02 09:07:29 UTC  APPLY  places=18 changed=9 page_sha256=952d8c28cbde459adf8c0f048cab6c85ea4c220f3a9f10be5bfad58a1b6e820b answers_sha256=0dd82c15227c5ed24aa6e7b18d14d55bbecfa74c967150b3677fadfa105ec8c6 unknown_commands=0
2026-12-02 09:07:29 UTC  DONE  all conditions hold
2026-12-02 09:37:26 UTC  DONE  all conditions hold
```
