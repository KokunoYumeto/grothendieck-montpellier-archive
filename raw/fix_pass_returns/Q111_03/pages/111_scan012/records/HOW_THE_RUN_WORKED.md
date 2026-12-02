# How the run worked: Q111_03_111_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q111_03_111_012

Page: cote 111, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 09:47:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 6 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:02:29 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=27
2026-12-02 09:04:11 UTC  CROP  P01 P01_c01.jpg scan_box=1226,181,1468,250 size=700x200
2026-12-02 09:04:11 UTC  CROP  P02 P02_c01.jpg scan_box=264,315,518,363 size=700x132
2026-12-02 09:04:11 UTC  CROP  P04 P04_c01.jpg scan_box=267,378,419,432 size=700x249
2026-12-02 09:04:11 UTC  CROP  P06 P06_c01.jpg scan_box=1533,452,1646,493 size=700x254
2026-12-02 09:04:12 UTC  CROP  P06 P06_c02.jpg scan_box=262,524,372,570 size=700x293
2026-12-02 09:04:12 UTC  CROP  P07 P07_c01.jpg scan_box=681,611,933,783 size=700x478
2026-12-02 09:04:12 UTC  CROP  P08 P08_c01.jpg scan_box=1001,814,1270,864 size=700x130
2026-12-02 09:04:12 UTC  CROP  P09 P09_c01.jpg scan_box=1355,759,1671,803 size=700x97
2026-12-02 09:04:12 UTC  CROP  P10 P10_c01.jpg scan_box=889,886,1035,933 size=700x225
2026-12-02 09:04:13 UTC  CROP  P12 P12_c01.jpg scan_box=267,1245,328,1289 size=700x505
2026-12-02 09:04:13 UTC  CROP  P14 P14_c01.jpg scan_box=488,1313,662,1362 size=700x197
2026-12-02 09:04:13 UTC  CROP  P16 P16_c01.jpg scan_box=980,1388,1124,1434 size=700x224
2026-12-02 09:04:13 UTC  CROP  P19 P19_c01.jpg scan_box=268,1530,588,1579 size=700x107
2026-12-02 09:04:13 UTC  CROP  P20 P20_c01.jpg scan_box=1143,1523,1282,1591 size=700x342
2026-12-02 09:04:14 UTC  CROP  P24 P24_c01.jpg scan_box=864,1742,966,1796 size=700x371
2026-12-02 09:04:14 UTC  CROP  P25 P25_c01.jpg scan_box=1569,1745,1683,1797 size=700x319
2026-12-02 09:04:14 UTC  CROP  P27 P27_c01.jpg scan_box=556,1927,712,1974 size=700x211
2026-12-02 09:04:14 UTC  CROP  P28 P28_c01.jpg scan_box=339,1684,720,1751 size=700x123 on=G06
2026-12-02 09:04:14 UTC  CROP  P28 P28_c02.jpg scan_box=722,1703,1325,1750 size=700x55 on=G06
2026-12-02 09:05:23 UTC  CROP  P28 P28_c03.jpg scan_box=48,2216,156,2333 size=646x700 on=page.jpg
2026-12-02 09:05:23 UTC  CROP  P02 P02_c02.jpg scan_box=1417,236,1672,283 size=700x129
2026-12-02 09:05:32 UTC  READINGS  places=18 letters=34 seen_sha256=e606cf9a279d0a2485c4466f69ba98686311d80e5efb2a5f9b119a923acfc8b8
2026-12-02 09:06:20 UTC  CROP  P01 P01_c02.jpg scan_box=1005,237,1308,289 size=700x120
2026-12-02 09:06:21 UTC  CROP  P09 P09_c02.jpg scan_box=1625,751,1687,815 size=678x700
2026-12-02 09:09:16 UTC  APPLY  places=18 changed=6 page_sha256=4f2d6bc6952d467162b5362e665898c01f2aa0c50f8b8d446d778e96fd82aab3 answers_sha256=868ae846b201271fd81be65594cd2e8ec58ffd5d8707534f93cbc86c9466601c unknown_commands=0
2026-12-02 09:09:16 UTC  DONE  all conditions hold
2026-12-02 09:47:52 UTC  DONE  all conditions hold
```
