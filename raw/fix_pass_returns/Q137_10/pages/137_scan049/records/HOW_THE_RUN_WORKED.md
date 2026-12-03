# How the run worked: Q137_10_137_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_10_137_049

Page: cote 137, scan 49. Written by tools/done.py from out/progress.log, 2026-12-03 12:49:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 11 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SENSE | 6 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 24 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:39:03 UTC  PLACES  places=27 pictures=7 his=0 placed_by_map=29
2026-12-03 12:40:15 UTC  CROP  P01 P01_c01.jpg scan_box=353,41,436,119 size=700x658
2026-12-03 12:40:15 UTC  CROP  P02 P02_c01.jpg scan_box=1055,50,1145,115 size=700x506
2026-12-03 12:40:15 UTC  CROP  P03 P03_c01.jpg scan_box=1137,53,1352,121 size=700x221
2026-12-03 12:40:15 UTC  CROP  P04 P04_c01.jpg scan_box=1374,60,1435,122 size=689x700
2026-12-03 12:40:15 UTC  CROP  P05 P05_c01.jpg scan_box=221,127,331,197 size=700x445
2026-12-03 12:40:15 UTC  CROP  P06 P06_c01.jpg scan_box=721,109,853,175 size=700x350
2026-12-03 12:40:15 UTC  CROP  P07 P07_c01.jpg scan_box=402,311,604,373 size=700x215
2026-12-03 12:40:16 UTC  CROP  P07 P07_c02.jpg scan_box=632,306,1015,368 size=700x113
2026-12-03 12:40:16 UTC  CROP  P08 P08_c01.jpg scan_box=153,346,459,423 size=700x176
2026-12-03 12:40:16 UTC  CROP  P09 P09_c01.jpg scan_box=167,467,421,526 size=700x163
2026-12-03 12:40:16 UTC  CROP  P09 P09_c02.jpg scan_box=431,465,679,519 size=700x152
2026-12-03 12:40:16 UTC  CROP  P10 P10_c01.jpg scan_box=796,475,977,531 size=700x217
2026-12-03 12:40:16 UTC  CROP  P12 P12_c01.jpg scan_box=857,511,971,579 size=700x418
2026-12-03 12:40:16 UTC  CROP  P13 P13_c01.jpg scan_box=177,599,276,666 size=700x474
2026-12-03 12:40:17 UTC  CROP  P14 P14_c01.jpg scan_box=673,601,873,668 size=700x234
2026-12-03 12:40:17 UTC  CROP  P16 P16_c01.jpg scan_box=440,662,606,740 size=700x329
2026-12-03 12:40:17 UTC  CROP  P17 P17_c01.jpg scan_box=260,816,492,889 size=700x220
2026-12-03 12:40:17 UTC  CROP  P18 P18_c01.jpg scan_box=502,899,795,967 size=700x162
2026-12-03 12:40:17 UTC  CROP  P21 P21_c01.jpg scan_box=659,1213,1023,1274 size=700x117
2026-12-03 12:40:17 UTC  CROP  P22 P22_c01.jpg scan_box=1119,1214,1201,1264 size=700x427
2026-12-03 12:40:18 UTC  CROP  P23 P23_c01.jpg scan_box=1202,1203,1440,1269 size=700x194
2026-12-03 12:40:18 UTC  CROP  P24 P24_c01.jpg scan_box=328,1366,664,1431 size=700x135
2026-12-03 12:40:18 UTC  CROP  P24 P24_c02.jpg scan_box=332,1437,671,1493 size=700x116
2026-12-03 12:40:18 UTC  CROP  P24 P24_c03.jpg scan_box=927,1371,1311,1489 size=700x215
2026-12-03 12:40:18 UTC  CROP  P25 P25_c01.jpg scan_box=163,1462,229,1513 size=700x541
2026-12-03 12:40:18 UTC  CROP  P26 P26_c01.jpg scan_box=414,1580,627,1648 size=700x223
2026-12-03 12:40:18 UTC  CROP  P27 P27_c01.jpg scan_box=520,1707,778,1765 size=700x157
2026-12-03 12:40:19 UTC  CROP  P27 P27_c02.jpg scan_box=750,1707,988,1770 size=700x185
2026-12-03 12:40:19 UTC  CROP  P28 P28_c01.jpg scan_box=529,1763,743,1811 size=700x157
2026-12-03 12:40:19 UTC  CROP  P28 P28_c02.jpg scan_box=723,1761,994,1815 size=700x139
2026-12-03 12:40:19 UTC  CROP  P29 P29_c01.jpg scan_box=465,1871,779,1935 size=700x143
2026-12-03 12:40:19 UTC  CROP  P29 P29_c02.jpg scan_box=771,1866,1002,1927 size=700x185
2026-12-03 12:40:19 UTC  CROP  P30 P30_c01.jpg scan_box=22,29,236,387 size=418x700 on=page.jpg
2026-12-03 12:40:20 UTC  CROP  P32 P32_c01.jpg scan_box=14,242,262,663 size=412x700 on=page.jpg
2026-12-03 12:41:48 UTC  CROP  P30 P30_c02.jpg scan_box=22,22,254,655 size=257x700 on=page.jpg
2026-12-03 12:41:48 UTC  CROP  P10 P10_c02.jpg scan_box=503,388,648,450 size=700x299 on=G02
2026-12-03 12:42:48 UTC  READINGS  places=27 letters=50 seen_sha256=e193351cb9e2697f32068e780d594cb8337fe0217adad24e3ba5d7fcd33057eb
2026-12-03 12:43:51 UTC  CROP  P18 P18_c02.jpg scan_box=187,926,251,973 size=700x514
2026-12-03 12:43:51 UTC  CROP  P30 P30_c03.jpg scan_box=103,209,236,409 size=466x700 on=page.jpg
2026-12-03 12:48:21 UTC  APPLY  places=27 changed=17 page_sha256=405e7e515ac341f641f53a8cda0597c301a5289be6a6d4b416844033697684f6 answers_sha256=4dbede0043a6374072d490aab45c690142107007f03bc1e6e802badf23500a34 unknown_commands=3
2026-12-03 12:48:21 UTC  DONE  all conditions hold
2026-12-03 12:49:00 UTC  APPLY  places=27 changed=17 page_sha256=3529aafdbd63754db4b1b7e493b5d25c3e7032ccd7162a101dbab9cf1e049a49 answers_sha256=0f47bdd9a1a4bf42f9866afb9f9c0acc4ee7cec9a35ab73d32edca8edff8fc07 unknown_commands=0
2026-12-03 12:49:00 UTC  DONE  all conditions hold
2026-12-03 12:49:31 UTC  DONE  all conditions hold
```
