# How the run worked: Q138_07_138_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_07_138_040

Page: cote 138, scan 40. Written by tools/done.py from out/progress.log, 2026-12-02 12:43:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:31:09 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=19
2026-12-02 12:32:48 UTC  CROP  P01 P01_c01.jpg scan_box=230,60,813,137 size=700x92
2026-12-02 12:32:49 UTC  CROP  P02 P02_c01.jpg scan_box=1013,155,1253,215 size=700x175
2026-12-02 12:32:49 UTC  CROP  P03 P03_c01.jpg scan_box=660,275,1065,400 size=700x216
2026-12-02 12:32:49 UTC  CROP  P03 P03_c02.jpg scan_box=240,309,335,375 size=700x486
2026-12-02 12:32:49 UTC  CROP  P05 P05_c01.jpg scan_box=256,466,332,546 size=665x700
2026-12-02 12:32:49 UTC  CROP  P06 P06_c01.jpg scan_box=872,486,1097,596 size=700x342
2026-12-02 12:32:49 UTC  CROP  P06 P06_c02.jpg scan_box=1166,476,1353,614 size=700x517
2026-12-02 12:32:50 UTC  CROP  P08 P08_c01.jpg scan_box=515,772,698,921 size=700x570
2026-12-02 12:32:50 UTC  CROP  P10 P10_c01.jpg scan_box=650,1208,841,1349 size=700x517
2026-12-02 12:32:50 UTC  CROP  P11 P11_c01.jpg scan_box=294,1498,493,1597 size=700x348
2026-12-02 12:32:50 UTC  CROP  P12 P12_c01.jpg scan_box=642,1570,826,1703 size=700x506
2026-12-02 12:32:50 UTC  CROP  P13 P13_c01.jpg scan_box=1223,1621,1403,1703 size=700x319
2026-12-02 12:32:51 UTC  CROP  P14 P14_c01.jpg scan_box=463,1794,886,2029 size=700x389
2026-12-02 12:32:51 UTC  CROP  P14 P14_c02.jpg scan_box=1112,1807,1593,2083 size=700x402
2026-12-02 12:32:51 UTC  CROP  P15 P15_c01.jpg scan_box=292,1991,721,2090 size=700x162
2026-12-02 12:32:51 UTC  CROP  P15 P15_c02.jpg scan_box=744,2023,949,2099 size=700x260
2026-12-02 12:32:51 UTC  CROP  P15 P15_c03.jpg scan_box=1020,2016,1323,2099 size=700x192
2026-12-02 12:32:52 UTC  CROP  P16 P16_c01.jpg scan_box=453,2059,573,2126 size=700x391
2026-12-02 12:32:52 UTC  CROP  P17 P17_c01.jpg scan_box=887,2078,1109,2148 size=700x221
2026-12-02 12:32:52 UTC  CROP  P18 P18_c01.jpg scan_box=493,2155,624,2234 size=700x422
2026-12-02 12:32:52 UTC  CROP  P19 P19_c01.jpg scan_box=1412,2235,1575,2327 size=700x395
2026-12-02 12:32:52 UTC  CROP  P21 P21_c01.jpg scan_box=131,2037,267,2301 size=361x700
2026-12-02 12:35:08 UTC  READINGS  places=17 letters=31 seen_sha256=948016094db9130766fe23ba125bf83600ebd27948cf59c041f7b04bd93fe6e5
2026-12-02 12:37:55 UTC  CROP  P11 P11_c02.jpg scan_box=403,1533,457,1579 size=700x596
2026-12-02 12:37:55 UTC  CROP  P03 P03_c03.jpg scan_box=250,802,361,878 size=700x479 on=G02
2026-12-02 12:40:46 UTC  APPLY  places=17 changed=9 page_sha256=eb849110029d523acc7a25c71e8102994ca1931bda5ddb4457d9ae2406006cff answers_sha256=1a941f94a69398589ef2311e6d217e22a7a6e3590a0b5e9da7e128a521efd584 unknown_commands=0
2026-12-02 12:40:46 UTC  DONE  all conditions hold
2026-12-02 12:43:33 UTC  DONE  all conditions hold
```
