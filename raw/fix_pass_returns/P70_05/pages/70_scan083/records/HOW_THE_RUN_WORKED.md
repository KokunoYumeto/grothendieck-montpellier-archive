# How the run worked: P70_05_70_083

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_05_70_083

Page: cote 70, scan 83. Written by tools/done.py from out/progress.log, 2026-12-02 08:30:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:01:23 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=7
2026-12-02 08:02:16 UTC  CROP  P01 P01_c01.jpg scan_box=471,19,872,124 size=700x183
2026-12-02 08:02:16 UTC  CROP  P01 P01_c02.jpg scan_box=999,34,1390,199 size=700x295
2026-12-02 08:02:16 UTC  CROP  P02 P02_c01.jpg scan_box=215,330,293,380 size=700x449
2026-12-02 08:02:16 UTC  CROP  P03 P03_c01.jpg scan_box=335,322,416,384 size=700x536
2026-12-02 08:02:17 UTC  CROP  P04 P04_c01.jpg scan_box=578,187,802,452 size=592x700
2026-12-02 08:02:17 UTC  CROP  P04 P04_c02.jpg scan_box=841,200,1240,328 size=700x225
2026-12-02 08:02:17 UTC  CROP  P05 P05_c01.jpg scan_box=188,750,267,822 size=700x638
2026-12-02 08:02:17 UTC  CROP  P06 P06_c01.jpg scan_box=414,733,494,795 size=700x542
2026-12-02 08:02:17 UTC  CROP  P07 P07_c01.jpg scan_box=269,543,340,603 size=700x592
2026-12-02 08:02:17 UTC  CROP  P08 P08_c01.jpg scan_box=292,896,375,974 size=700x658
2026-12-02 08:02:17 UTC  CROP  P09 P09_c01.jpg scan_box=47,513,103,589 size=516x700
2026-12-02 08:02:18 UTC  CROP  P10 P10_c01.jpg scan_box=530,469,617,568 size=615x700
2026-12-02 08:02:18 UTC  CROP  P11 P11_c01.jpg scan_box=259,683,324,740 size=700x614
2026-12-02 08:02:18 UTC  CROP  P12 P12_c01.jpg scan_box=312,686,380,745 size=700x607
2026-12-02 08:02:18 UTC  CROP  P13 P13_c01.jpg scan_box=251,737,322,794 size=700x562
2026-12-02 08:02:18 UTC  CROP  P14 P14_c01.jpg scan_box=646,530,937,741 size=700x508
2026-12-02 08:02:18 UTC  CROP  P14 P14_c02.jpg scan_box=1182,765,1517,867 size=700x213
2026-12-02 08:02:18 UTC  CROP  P15 P15_c01.jpg scan_box=165,1047,707,1141 size=700x121
2026-12-02 08:02:19 UTC  CROP  P16 P16_c01.jpg scan_box=279,1211,738,1403 size=700x293
2026-12-02 08:02:19 UTC  CROP  P16 P16_c02.jpg scan_box=1070,1198,1473,1408 size=700x365
2026-12-02 08:02:19 UTC  CROP  P17 P17_c01.jpg scan_box=293,1434,814,1672 size=700x320
2026-12-02 08:02:19 UTC  CROP  P17 P17_c02.jpg scan_box=1066,1479,1498,1659 size=700x292
2026-12-02 08:02:19 UTC  CROP  P18 P18_c01.jpg scan_box=220,1672,777,1841 size=700x212
2026-12-02 08:03:21 UTC  READINGS  places=18 letters=36 seen_sha256=6c57741eaa1fd3f2ac9bb1afeb9c7bcdc5708d1de6a3e0ebb5d4a3eaecedb535
2026-12-02 08:03:34 UTC  CROP  P15 P15_c02.jpg scan_box=846,1038,1118,1133 size=700x244
2026-12-02 08:05:20 UTC  APPLY  places=18 changed=5 page_sha256=82eddaefdb48a197809da9484aa92319e7cbbaccd64e08816ee1423671ea745e answers_sha256=cce4544d93fa92bdb107787554e23335205bef9534ce700f23b7d6bbaf465f13 unknown_commands=0
2026-12-02 08:05:20 UTC  DONE  all conditions hold
2026-12-02 08:17:13 UTC  DONE  all conditions hold
2026-12-02 08:30:59 UTC  DONE  all conditions hold
```
