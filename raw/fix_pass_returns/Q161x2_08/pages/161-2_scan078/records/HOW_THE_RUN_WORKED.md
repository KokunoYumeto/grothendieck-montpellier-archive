# How the run worked: Q161x2_08_161-2_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_08_161-2_078

Page: cote 161-2, scan 78. Written by tools/done.py from out/progress.log, 2026-12-02 09:00:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 3 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 22 |
| low | 7 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 26 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:48:27 UTC  PLACES  places=33 pictures=9 his=0 placed_by_map=38
2026-12-02 08:50:58 UTC  CROP  P06 P06_c01.jpg scan_box=444,357,515,399 size=700x414
2026-12-02 08:50:58 UTC  CROP  P07 P07_c01.jpg scan_box=532,411,1123,475 size=700x76
2026-12-02 08:50:58 UTC  CROP  P08 P08_c01.jpg scan_box=541,622,687,688 size=700x316
2026-12-02 08:50:58 UTC  CROP  P10 P10_c01.jpg scan_box=454,895,961,948 size=700x73
2026-12-02 08:50:59 UTC  CROP  P10 P10_c02.jpg scan_box=448,952,794,1067 size=700x233
2026-12-02 08:50:59 UTC  CROP  P10 P10_c03.jpg scan_box=422,1100,865,1302 size=700x319
2026-12-02 08:50:59 UTC  CROP  P11 P11_c01.jpg scan_box=251,1384,589,1423 size=700x81
2026-12-02 08:50:59 UTC  CROP  P12 P12_c01.jpg scan_box=522,1414,683,1469 size=700x239
2026-12-02 08:50:59 UTC  CROP  P13 P13_c01.jpg scan_box=408,1483,513,1542 size=700x393
2026-12-02 08:50:59 UTC  CROP  P14 P14_c01.jpg scan_box=459,1659,533,1700 size=700x388
2026-12-02 08:51:00 UTC  CROP  P15 P15_c01.jpg scan_box=265,1725,521,1785 size=700x164
2026-12-02 08:51:00 UTC  CROP  P16 P16_c01.jpg scan_box=729,1723,841,1781 size=700x362
2026-12-02 08:51:00 UTC  CROP  P17 P17_c01.jpg scan_box=352,1792,459,1841 size=700x321
2026-12-02 08:51:00 UTC  CROP  P18 P18_c01.jpg scan_box=665,1759,1053,1808 size=700x88
2026-12-02 08:51:00 UTC  CROP  P19 P19_c01.jpg scan_box=1126,1797,1250,1851 size=700x305
2026-12-02 08:51:00 UTC  CROP  P20 P20_c01.jpg scan_box=1485,1778,1699,1836 size=700x190
2026-12-02 08:51:00 UTC  CROP  P21 P21_c01.jpg scan_box=882,1932,997,1994 size=700x377
2026-12-02 08:51:01 UTC  CROP  P22 P22_c01.jpg scan_box=816,2044,1405,2115 size=700x84
2026-12-02 08:51:01 UTC  CROP  P23 P23_c01.jpg scan_box=282,2202,754,2257 size=700x82
2026-12-02 08:51:01 UTC  CROP  P24 P24_c01.jpg scan_box=490,2248,815,2333 size=700x183
2026-12-02 08:51:01 UTC  CROP  P25 P25_c01.jpg scan_box=754,2275,894,2337 size=700x310
2026-12-02 08:51:01 UTC  CROP  P26 P26_c01.jpg scan_box=914,2236,1207,2313 size=700x184
2026-12-02 08:51:01 UTC  CROP  P30 P30_c01.jpg scan_box=296,2545,440,2624 size=700x384
2026-12-02 08:51:02 UTC  CROP  P31 P31_c01.jpg scan_box=496,2554,613,2603 size=700x293
2026-12-02 08:51:02 UTC  CROP  P32 P32_c01.jpg scan_box=1542,2550,1632,2624 size=700x576
2026-12-02 08:51:02 UTC  CROP  P33 P33_c01.jpg scan_box=445,2623,568,2673 size=700x285
2026-12-02 08:51:02 UTC  CROP  P35 P35_c01.jpg scan_box=1553,2624,1694,2679 size=700x273
2026-12-02 08:51:02 UTC  CROP  P36 P36_c01.jpg scan_box=835,2695,957,2744 size=700x281
2026-12-02 08:51:02 UTC  CROP  P37 P37_c01.jpg scan_box=1028,2656,1123,2718 size=700x457
2026-12-02 08:51:02 UTC  CROP  P38 P38_c01.jpg scan_box=1462,2685,1672,2742 size=700x190
2026-12-02 08:51:03 UTC  CROP  P39 P39_c01.jpg scan_box=8,1478,441,1756 size=700x449 on=page.jpg
2026-12-02 08:51:03 UTC  CROP  P40 P40_c01.jpg scan_box=18,1733,241,1802 size=700x217 on=G05
2026-12-02 08:51:03 UTC  CROP  P41 P41_c01.jpg scan_box=44,1852,256,1907 size=700x182 on=G05
2026-12-02 08:51:03 UTC  CROP  P42 P42_c01.jpg scan_box=29,2346,237,2610 size=552x700
2026-12-02 08:52:44 UTC  READINGS  places=33 letters=66 seen_sha256=6e2bbd29a9cad84ce80039c585c5443cb43eba7df2a74e393c584055c82a6809
2026-12-02 08:54:41 UTC  CROP  P08 P08_c02.jpg scan_box=679,618,875,678 size=700x214
2026-12-02 08:54:41 UTC  CROP  P10 P10_c04.jpg scan_box=423,1159,548,1219 size=700x336
2026-12-02 08:54:41 UTC  CROP  P39 P39_c02.jpg scan_box=246,1407,582,1677 size=700x562 on=page.jpg
2026-12-02 08:54:41 UTC  CROP  X01 X01_c01.jpg scan_box=1492,2403,1656,2465 size=700x265 on=G07
2026-12-02 08:58:54 UTC  APPLY  places=33 changed=6 page_sha256=d1dac99f1ad0f9880e56da4419eb793cb556ce14d07e15297dfc69d6b36586b5 answers_sha256=6b8702cecbe49c73fdb0c684f6a69d795cfd3cd869e4a08c7f5f053c12b116d4 unknown_commands=0
2026-12-02 08:58:54 UTC  DONE  all conditions hold
2026-12-02 09:00:31 UTC  DONE  all conditions hold
2026-12-02 09:00:32 UTC  DONE  all conditions hold
```
