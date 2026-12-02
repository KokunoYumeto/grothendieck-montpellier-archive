# How the run worked: Q105_01_105_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q105_01_105_028

Page: cote 105, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 12:15:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 9 |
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
| PAGE | 5 |
| SKELETON | 5 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 22 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 8 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:46:05 UTC  PLACES  places=27 pictures=5 his=0 placed_by_map=28
2026-12-02 11:48:32 UTC  CROP  P01 P01_c01.jpg scan_box=287,110,537,230 size=700x336
2026-12-02 11:48:33 UTC  CROP  P03 P03_c01.jpg scan_box=455,340,607,479 size=700x640
2026-12-02 11:48:33 UTC  CROP  P04 P04_c01.jpg scan_box=652,527,984,745 size=700x460
2026-12-02 11:48:34 UTC  CROP  P04 P04_c02.jpg scan_box=1307,581,1684,827 size=700x457
2026-12-02 11:48:34 UTC  CROP  P04 P04_c03.jpg scan_box=1669,574,1969,827 size=700x590
2026-12-02 11:48:35 UTC  CROP  P05 P05_c01.jpg scan_box=334,861,773,996 size=700x215
2026-12-02 11:48:35 UTC  CROP  P06 P06_c01.jpg scan_box=487,976,816,1062 size=700x183
2026-12-02 11:48:36 UTC  CROP  P07 P07_c01.jpg scan_box=576,933,761,1020 size=700x329
2026-12-02 11:48:36 UTC  CROP  P08 P08_c01.jpg scan_box=976,807,1259,1015 size=700x514
2026-12-02 11:48:37 UTC  CROP  P09 P09_c01.jpg scan_box=765,1053,944,1173 size=700x469
2026-12-02 11:48:37 UTC  CROP  P10 P10_c01.jpg scan_box=516,1142,867,1227 size=700x170
2026-12-02 11:48:38 UTC  CROP  P11 P11_c01.jpg scan_box=846,1126,961,1233 size=700x651
2026-12-02 11:48:38 UTC  CROP  P12 P12_c01.jpg scan_box=443,1208,571,1307 size=700x541
2026-12-02 11:48:39 UTC  CROP  P13 P13_c01.jpg scan_box=445,1272,933,1393 size=700x174
2026-12-02 11:48:39 UTC  CROP  P14 P14_c01.jpg scan_box=447,1382,891,1485 size=700x162
2026-12-02 11:48:39 UTC  CROP  P17 P17_c01.jpg scan_box=254,1619,646,1717 size=700x175
2026-12-02 11:48:40 UTC  CROP  P20 P20_c01.jpg scan_box=1902,1659,2152,1780 size=700x339
2026-12-02 11:48:40 UTC  CROP  P21 P21_c01.jpg scan_box=266,1720,397,1955 size=390x700
2026-12-02 11:48:41 UTC  CROP  P24 P24_c01.jpg scan_box=530,2325,708,2439 size=700x448
2026-12-02 11:48:41 UTC  CROP  P25 P25_c01.jpg scan_box=615,2580,894,2725 size=700x364 on=G05
2026-12-02 11:48:42 UTC  CROP  P25 P25_c02.jpg scan_box=838,2598,993,2783 size=586x700 on=G05
2026-12-02 11:48:42 UTC  CROP  P26 P26_c01.jpg scan_box=1350,2565,1607,2644 size=700x215 on=G05
2026-12-02 11:48:43 UTC  CROP  P27 P27_c01.jpg scan_box=87,1859,153,2211 size=131x700
2026-12-02 11:48:43 UTC  CROP  P28 P28_c01.jpg scan_box=1951,2624,2189,2706 size=700x241
2026-12-02 11:48:43 UTC  CROP  P28 P28_c02.jpg scan_box=1870,2751,2144,2829 size=700x199
2026-12-02 11:48:44 UTC  CROP  P30 P30_c01.jpg scan_box=134,2583,526,2727 size=700x257 on=G05
2026-12-02 11:50:27 UTC  READINGS  places=27 letters=52 seen_sha256=0af7cda759b2e74f8aeecb61594d265f1bea9a1d1730a4a571691d1df854e5d1
2026-12-02 11:52:14 UTC  CROP  P04 P04_c04.jpg scan_box=985,480,1151,691 size=551x700 on=G02
2026-12-02 11:52:14 UTC  CROP  P22 P22_c01.jpg scan_box=316,2030,711,2143 size=700x200 on=G04
2026-12-02 11:52:15 UTC  CROP  P25 P25_c03.jpg scan_box=932,2697,1128,2788 size=700x325 on=G05
2026-12-02 11:52:16 UTC  CROP  P26 P26_c02.jpg scan_box=1139,2566,1329,2636 size=700x258 on=G05
2026-12-02 11:52:16 UTC  CROP  P28 P28_c03.jpg scan_box=167,2177,352,2514 size=384x700 on=G04
2026-12-02 11:52:17 UTC  CROP  P30 P30_c02.jpg scan_box=1658,2622,2025,2757 size=700x257 on=G05
2026-12-02 11:52:17 UTC  CROP  P30 P30_c03.jpg scan_box=1635,2763,2003,2876 size=700x215 on=G05
2026-12-02 11:52:18 UTC  CROP  X01 X01_c01.jpg scan_box=126,2579,526,2746 size=700x292 on=G05
2026-12-02 11:53:04 UTC  CROP  P22 P22_c02.jpg scan_box=594,2016,896,2136 size=700x278 on=G04
2026-12-02 12:00:24 UTC  APPLY  places=27 changed=16 page_sha256=85d6bb14c107ce5db5d39df108660b69d1d715239db8838b13720b76693eb5c4 answers_sha256=860059ddcdbdad8e806960403af2227bae67c3c8cfbb1206cfbc9ea91c9ade5c unknown_commands=1
2026-12-02 12:00:25 UTC  DONE  all conditions hold
2026-12-02 12:14:42 UTC  APPLY  places=27 changed=16 page_sha256=85d6bb14c107ce5db5d39df108660b69d1d715239db8838b13720b76693eb5c4 answers_sha256=494b9de61d577edf237c2287ca00bd2fa231d17dd91cb6b8579dd22387076fcb unknown_commands=1
2026-12-02 12:14:42 UTC  DONE  all conditions hold
2026-12-02 12:15:36 UTC  DONE  all conditions hold
```
