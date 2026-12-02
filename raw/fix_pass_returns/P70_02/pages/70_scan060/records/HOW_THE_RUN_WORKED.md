# How the run worked: P70_02_70_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_02_70_060

Page: cote 70, scan 60. Written by tools/done.py from out/progress.log, 2026-12-02 08:15:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 26 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| PLAIN | 4 |
| STROKE | 20 |

| confidence | places |
|---|---|
| high | 28 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 18 |
| kept, without a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:41:25 UTC  PLACES  places=30 pictures=3 his=0 placed_by_map=0
2026-12-01 18:42:04 UTC  CROP  P01 P01_c01.jpg scan_box=223,31,627,180 size=700x258 on=page.jpg
2026-12-01 18:42:05 UTC  CROP  P02 P02_c01.jpg scan_box=702,0,1069,347 size=700x662 on=page.jpg
2026-12-01 18:42:06 UTC  CROP  P07 P07_c01.jpg scan_box=762,123,842,215 size=609x700 on=page.jpg
2026-12-01 18:42:07 UTC  CROP  P08 P08_c01.jpg scan_box=849,35,938,116 size=700x637 on=page.jpg
2026-12-01 18:42:08 UTC  CROP  P09 P09_c01.jpg scan_box=857,219,974,331 size=700x670 on=page.jpg
2026-12-01 18:42:08 UTC  CROP  P10 P10_c01.jpg scan_box=838,0,938,72 size=700x504 on=page.jpg
2026-12-01 18:42:09 UTC  CROP  P11 P11_c01.jpg scan_box=726,139,846,235 size=700x560 on=page.jpg
2026-12-01 18:42:09 UTC  CROP  P12 P12_c01.jpg scan_box=786,15,878,128 size=570x700 on=page.jpg
2026-12-01 18:42:09 UTC  CROP  P13 P13_c01.jpg scan_box=810,183,918,283 size=700x648 on=page.jpg
2026-12-01 18:42:10 UTC  CROP  P14 P14_c01.jpg scan_box=869,119,974,215 size=700x640 on=page.jpg
2026-12-01 18:42:10 UTC  CROP  P16 P16_c01.jpg scan_box=885,0,1030,116 size=700x560 on=page.jpg
2026-12-01 18:42:11 UTC  CROP  P19 P19_c01.jpg scan_box=347,259,858,802 size=659x700 on=page.jpg
2026-12-01 18:42:11 UTC  CROP  P21 P21_c01.jpg scan_box=398,512,465,570 size=700x606 on=G02
2026-12-01 18:42:12 UTC  CROP  P22 P22_c01.jpg scan_box=636,369,696,426 size=700x665 on=G02
2026-12-01 18:42:13 UTC  CROP  P23 P23_c01.jpg scan_box=619,615,680,673 size=700x666 on=G03
2026-12-01 18:42:13 UTC  CROP  P24 P24_c01.jpg scan_box=385,276,435,337 size=574x700 on=G02
2026-12-01 18:42:14 UTC  CROP  P25 P25_c01.jpg scan_box=528,419,595,463 size=700x460 on=G02
2026-12-01 18:42:15 UTC  CROP  P26 P26_c01.jpg scan_box=494,542,619,654 size=700x627 on=page.jpg
2026-12-01 18:42:15 UTC  CROP  P27 P27_c01.jpg scan_box=372,394,445,445 size=700x489 on=G02
2026-12-01 18:42:16 UTC  CROP  P28 P28_c01.jpg scan_box=684,452,754,508 size=700x560 on=G02
2026-12-01 18:42:17 UTC  CROP  P29 P29_c01.jpg scan_box=551,481,607,538 size=688x700 on=G02
2026-12-01 18:42:17 UTC  CROP  P30 P30_c01.jpg scan_box=478,347,555,430 size=649x700 on=G02
2026-12-01 18:42:17 UTC  CROP  P31 P31_c01.jpg scan_box=458,614,571,734 size=659x700 on=page.jpg
2026-12-01 18:42:18 UTC  CROP  P32 P32_c01.jpg scan_box=738,335,827,433 size=636x700 on=G02
2026-12-01 18:42:51 UTC  CROP  P08 P08_c02.jpg scan_box=917,23,982,116 size=489x700 on=page.jpg
2026-12-01 18:42:52 UTC  CROP  P11 P11_c02.jpg scan_box=861,83,926,136 size=700x571 on=page.jpg
2026-12-01 18:42:52 UTC  CROP  P12 P12_c02.jpg scan_box=814,203,870,267 size=612x700 on=page.jpg
2026-12-01 18:42:55 UTC  CROP  P13 P13_c02.jpg scan_box=782,59,846,112 size=700x580 on=page.jpg
2026-12-01 18:42:57 UTC  CROP  P16 P16_c02.jpg scan_box=865,43,926,108 size=657x700 on=page.jpg
2026-12-01 18:43:36 UTC  READINGS  places=30 letters=60 seen_sha256=1e9b38a95462600d6a400f44d6171fa735cbb9c84f615c4c3841782ea0b5b728
2026-12-02 07:58:06 UTC  CROP  P01 P01_c02.jpg scan_box=474,19,627,180 size=665x700 on=page.jpg
2026-12-02 07:58:07 UTC  CROP  P28 P28_c02.jpg scan_box=654,418,794,515 size=700x485 on=G02
2026-12-02 07:58:07 UTC  CROP  P32 P32_c02.jpg scan_box=749,355,854,437 size=700x547 on=G02
2026-12-02 07:59:37 UTC  APPLY  places=30 changed=5 page_sha256=74848e1ecac8f6602ab2b0e84ac8a99e9aea5034b2f55c77a8771330c03b3991 answers_sha256=a97c38309a0f8a09ce08b7954a854ea59b4e2d936078a91df33dee09cb314ac3 unknown_commands=0
2026-12-02 07:59:38 UTC  DONE  all conditions hold
2026-12-02 08:15:56 UTC  DONE  all conditions hold
```
