# How the run worked: Q84_12_84_111

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_12_84_111

Page: cote 84, scan 111. Written by tools/done.py from out/progress.log, 2026-12-02 12:18:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 7 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:47:03 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=27
2026-12-02 11:48:37 UTC  CROP  P01 P01_c01.jpg scan_box=352,136,555,182 size=700x159
2026-12-02 11:48:37 UTC  CROP  P02 P02_c01.jpg scan_box=714,195,1046,259 size=700x135
2026-12-02 11:48:37 UTC  CROP  P04 P04_c01.jpg scan_box=535,382,792,502 size=700x327
2026-12-02 11:48:38 UTC  CROP  P05 P05_c01.jpg scan_box=976,390,1256,451 size=700x152
2026-12-02 11:48:38 UTC  CROP  P06 P06_c01.jpg scan_box=941,494,1001,548 size=700x630
2026-12-02 11:48:38 UTC  CROP  P07 P07_c01.jpg scan_box=1058,494,1132,550 size=700x530
2026-12-02 11:48:38 UTC  CROP  P08 P08_c01.jpg scan_box=242,560,400,654 size=700x416
2026-12-02 11:48:38 UTC  CROP  P09 P09_c01.jpg scan_box=484,565,658,632 size=700x270
2026-12-02 11:48:38 UTC  CROP  P11 P11_c01.jpg scan_box=715,629,1011,696 size=700x158
2026-12-02 11:48:38 UTC  CROP  P12 P12_c01.jpg scan_box=665,686,864,741 size=700x193
2026-12-02 11:48:39 UTC  CROP  P14 P14_c01.jpg scan_box=594,711,1053,765 size=700x82
2026-12-02 11:48:39 UTC  CROP  P15 P15_c01.jpg scan_box=1025,730,1277,794 size=700x178
2026-12-02 11:48:39 UTC  CROP  P17 P17_c01.jpg scan_box=360,823,606,903 size=700x228
2026-12-02 11:48:39 UTC  CROP  P19 P19_c01.jpg scan_box=739,970,1260,1147 size=700x238
2026-12-02 11:48:39 UTC  CROP  P20 P20_c01.jpg scan_box=267,1214,407,1284 size=700x350
2026-12-02 11:48:39 UTC  CROP  P22 P22_c01.jpg scan_box=702,1351,1083,1678 size=700x601
2026-12-02 11:48:40 UTC  CROP  P23 P23_c01.jpg scan_box=219,1510,636,1782 size=700x457
2026-12-02 11:48:40 UTC  CROP  P24 P24_c01.jpg scan_box=315,1779,554,1868 size=700x261
2026-12-02 11:48:40 UTC  CROP  P25 P25_c01.jpg scan_box=407,1854,473,1920 size=700x700
2026-12-02 11:48:40 UTC  CROP  P26 P26_c01.jpg scan_box=497,1848,601,1921 size=700x491
2026-12-02 11:48:40 UTC  CROP  P27 P27_c01.jpg scan_box=878,2112,1114,2189 size=700x228
2026-12-02 11:48:40 UTC  CROP  P27 P27_c02.jpg scan_box=788,1932,1150,2000 size=700x131
2026-12-02 11:50:10 UTC  CROP  P27 P27_c03.jpg scan_box=622,2115,1118,2188 size=700x103
2026-12-02 11:50:52 UTC  READINGS  places=21 letters=42 seen_sha256=6c80058028f63f533d7fc7d902cde5623dbb43440b080782f67afc6be19b3fac
2026-12-02 11:52:24 UTC  CROP  P27 P27_c04.jpg scan_box=968,1930,1051,2004 size=700x624
2026-12-02 11:52:25 UTC  CROP  X01 X01_c01.jpg scan_box=911,1769,1153,1854 size=700x246 on=G05
2026-12-02 11:52:25 UTC  CROP  X02 X02_c01.jpg scan_box=1447,1761,1666,1850 size=700x284 on=G05
2026-12-02 11:55:23 UTC  APPLY  places=21 changed=3 page_sha256=04ac8d8dc02f8f8dfcfb7e101adece0bb1ee6d9d94280d701bd1911730195f3b answers_sha256=524b6a69150259b5c584117c0bc23d6cd2c21fb47d3aa37247287133bf87c895 unknown_commands=0
2026-12-02 11:55:23 UTC  DONE  all conditions hold
2026-12-02 12:18:44 UTC  DONE  all conditions hold
```
