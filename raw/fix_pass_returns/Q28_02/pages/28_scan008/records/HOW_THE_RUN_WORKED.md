# How the run worked: Q28_02_28_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q28_02_28_008

Page: cote 28, scan 8. Written by tools/done.py from out/progress.log, 2026-12-03 15:29:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:24:03 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=21
2026-12-03 15:24:57 UTC  CROP  P01 P01_c01.jpg scan_box=433,90,776,166 size=700x155
2026-12-03 15:24:57 UTC  CROP  P02 P02_c01.jpg scan_box=440,175,860,277 size=700x170
2026-12-03 15:24:58 UTC  CROP  P02 P02_c02.jpg scan_box=417,277,847,374 size=700x158
2026-12-03 15:24:58 UTC  CROP  P03 P03_c01.jpg scan_box=407,507,883,652 size=700x213
2026-12-03 15:24:58 UTC  CROP  P03 P03_c02.jpg scan_box=741,525,1189,653 size=700x200
2026-12-03 15:24:58 UTC  CROP  P04 P04_c01.jpg scan_box=848,636,1213,713 size=700x148
2026-12-03 15:24:59 UTC  CROP  P05 P05_c01.jpg scan_box=371,816,510,872 size=700x282
2026-12-03 15:24:59 UTC  CROP  P06 P06_c01.jpg scan_box=506,817,632,875 size=700x322
2026-12-03 15:24:59 UTC  CROP  P07 P07_c01.jpg scan_box=1284,714,1660,873 size=700x296
2026-12-03 15:24:59 UTC  CROP  P07 P07_c02.jpg scan_box=1300,867,1673,989 size=700x229
2026-12-03 15:25:00 UTC  CROP  P08 P08_c01.jpg scan_box=55,983,232,1063 size=700x316
2026-12-03 15:25:00 UTC  CROP  P09 P09_c01.jpg scan_box=1006,983,1388,1061 size=700x143
2026-12-03 15:25:00 UTC  CROP  P10 P10_c01.jpg scan_box=367,1070,574,1132 size=700x210
2026-12-03 15:25:01 UTC  CROP  P11 P11_c01.jpg scan_box=373,1144,526,1239 size=700x435
2026-12-03 15:25:01 UTC  CROP  P11 P11_c02.jpg scan_box=342,1212,747,1296 size=700x145
2026-12-03 15:25:01 UTC  CROP  P11 P11_c03.jpg scan_box=920,1331,1662,1428 size=700x92
2026-12-03 15:25:01 UTC  CROP  P12 P12_c01.jpg scan_box=321,1461,835,1670 size=700x285
2026-12-03 15:25:02 UTC  CROP  P14 P14_c01.jpg scan_box=1315,1632,1516,1742 size=700x383
2026-12-03 15:25:02 UTC  CROP  P15 P15_c01.jpg scan_box=1493,1634,1671,1738 size=700x409
2026-12-03 15:25:02 UTC  CROP  P16 P16_c01.jpg scan_box=253,1750,377,1817 size=700x378
2026-12-03 15:25:03 UTC  CROP  P17 P17_c01.jpg scan_box=567,1746,737,1814 size=700x280
2026-12-03 15:25:03 UTC  CROP  P18 P18_c01.jpg scan_box=1337,1734,1487,1811 size=700x359
2026-12-03 15:25:03 UTC  CROP  P20 P20_c01.jpg scan_box=934,1911,1201,1990 size=700x207
2026-12-03 15:25:04 UTC  CROP  P21 P21_c01.jpg scan_box=1256,1898,1466,2062 size=700x547
2026-12-03 15:26:19 UTC  READINGS  places=19 letters=38 seen_sha256=8f69f447ef6a3391708a92681665d329a53427ee23834ded27e52e5b3c8998eb
2026-12-03 15:27:01 UTC  CROP  P03 P03_c03.jpg scan_box=718,486,984,566 size=700x211
2026-12-03 15:27:01 UTC  CROP  P11 P11_c04.jpg scan_box=402,1327,764,1434 size=700x207
2026-12-03 15:29:32 UTC  APPLY  places=19 changed=9 page_sha256=bf0f67ef72e7312c56a5747d49abfe25c1ea7a30ed0fa6d7cf7b9160c85ab975 answers_sha256=7164c4c1551a8c6933965caebe428cc125bf4792d2f6a87e9dd2e7ddfa498c89 unknown_commands=0
2026-12-03 15:29:32 UTC  DONE  all conditions hold
```
