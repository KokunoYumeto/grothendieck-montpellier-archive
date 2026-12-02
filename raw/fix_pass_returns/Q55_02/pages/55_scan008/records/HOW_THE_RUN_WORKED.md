# How the run worked: Q55_02_55_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q55_02_55_008

Page: cote 55, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 09:08:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 10 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 6 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:30:59 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=19
2026-12-02 08:32:28 UTC  CROP  P01 P01_c01.jpg scan_box=302,77,402,147 size=700x490
2026-12-02 08:32:28 UTC  CROP  P02 P02_c01.jpg scan_box=392,309,771,402 size=700x172
2026-12-02 08:32:29 UTC  CROP  P03 P03_c01.jpg scan_box=1431,398,1687,470 size=700x197
2026-12-02 08:32:29 UTC  CROP  P06 P06_c01.jpg scan_box=551,725,1009,824 size=700x151 on=G03
2026-12-02 08:32:29 UTC  CROP  P08 P08_c01.jpg scan_box=343,841,741,970 size=700x227
2026-12-02 08:32:29 UTC  CROP  P09 P09_c01.jpg scan_box=948,1305,1378,1472 size=700x272
2026-12-02 08:32:29 UTC  CROP  P10 P10_c01.jpg scan_box=926,1482,1196,1574 size=700x239 on=G05
2026-12-02 08:32:30 UTC  CROP  P11 P11_c01.jpg scan_box=1281,1561,1691,1654 size=700x159
2026-12-02 08:32:30 UTC  CROP  P12 P12_c01.jpg scan_box=824,1695,888,1756 size=700x667
2026-12-02 08:32:30 UTC  CROP  P14 P14_c01.jpg scan_box=660,1798,772,1885 size=700x544
2026-12-02 08:32:30 UTC  CROP  P15 P15_c01.jpg scan_box=992,1887,1098,1955 size=700x449
2026-12-02 08:32:30 UTC  CROP  P18 P18_c01.jpg scan_box=463,2085,570,2146 size=700x399
2026-12-02 08:32:31 UTC  CROP  P19 P19_c01.jpg scan_box=681,2063,987,2147 size=700x192
2026-12-02 08:32:31 UTC  CROP  P20 P20_c01.jpg scan_box=1128,2105,1650,2164 size=700x79 on=G06
2026-12-02 08:32:31 UTC  CROP  P20 P20_c02.jpg scan_box=1110,2151,1663,2208 size=700x72 on=G06
2026-12-02 08:34:08 UTC  READINGS  places=18 letters=36 seen_sha256=ec880dfad2241314047b3215f1142f9fda325134cdf8ec22191b61246c5cfa60
2026-12-02 08:35:55 UTC  CROP  P19 P19_c02.jpg scan_box=685,2074,831,2136 size=700x297
2026-12-02 08:35:56 UTC  CROP  P20 P20_c03.jpg scan_box=1252,2154,1431,2210 size=700x219 on=G06
2026-12-02 08:35:56 UTC  CROP  X01 X01_c01.jpg scan_box=993,949,1530,1076 size=700x166 on=page.jpg
2026-12-02 08:35:57 UTC  CROP  X02 X02_c01.jpg scan_box=327,811,962,969 size=700x174 on=page.jpg
2026-12-02 08:36:24 UTC  CROP  X01 X01_c02.jpg scan_box=1123,1028,1664,1154 size=700x163 on=page.jpg
2026-12-02 08:38:20 UTC  APPLY  places=18 changed=8 page_sha256=56c2f94648b4cbed18301e78478b658c648729fd7f631c1907ed46f01413ae7f answers_sha256=5f8d41ec6e12edfb9ff23b63b045f97aaf4d505bbc503f69dc23070dd657ce70 unknown_commands=0
2026-12-02 08:38:20 UTC  DONE  all conditions hold
2026-12-02 09:08:34 UTC  DONE  all conditions hold
```
