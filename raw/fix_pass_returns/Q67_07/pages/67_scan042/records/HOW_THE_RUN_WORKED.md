# How the run worked: Q67_07_67_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_07_67_042

Page: cote 67, scan 42. Written by tools/done.py from out/progress.log, 2026-12-02 12:52:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 9 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:35:22 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=19
2026-12-02 12:37:03 UTC  CROP  P01 P01_c01.jpg scan_box=1506,153,1598,229 size=700x578
2026-12-02 12:37:03 UTC  CROP  P03 P03_c01.jpg scan_box=283,381,478,522 size=700x506
2026-12-02 12:37:03 UTC  CROP  P04 P04_c01.jpg scan_box=445,540,587,632 size=700x454
2026-12-02 12:37:03 UTC  CROP  P05 P05_c01.jpg scan_box=708,898,1223,995 size=700x132
2026-12-02 12:37:04 UTC  CROP  P06 P06_c01.jpg scan_box=1431,868,1696,960 size=700x243
2026-12-02 12:37:04 UTC  CROP  P07 P07_c01.jpg scan_box=1235,962,1716,1069 size=700x156
2026-12-02 12:37:04 UTC  CROP  P10 P10_c01.jpg scan_box=784,1594,1149,1732 size=700x265
2026-12-02 12:37:04 UTC  CROP  P12 P12_c01.jpg scan_box=874,2005,1360,2132 size=700x183
2026-12-02 12:37:05 UTC  CROP  P13 P13_c01.jpg scan_box=1007,2292,1363,2389 size=700x191
2026-12-02 12:37:05 UTC  CROP  P15 P15_c01.jpg scan_box=1040,2485,1391,2599 size=700x227
2026-12-02 12:37:05 UTC  CROP  P17 P17_c01.jpg scan_box=214,2565,822,2692 size=700x146
2026-12-02 12:37:05 UTC  CROP  P18 P18_c01.jpg scan_box=679,2663,1014,2772 size=700x228
2026-12-02 12:37:06 UTC  CROP  P18 P18_c02.jpg scan_box=1381,2602,1830,2709 size=700x167
2026-12-02 12:37:06 UTC  CROP  P20 P20_c01.jpg scan_box=1830,2539,2195,2859 size=700x614 on=G04
2026-12-02 12:37:06 UTC  CROP  X01 X01_c01.jpg scan_box=851,1114,1035,1224 size=700x418 on=G02
2026-12-02 12:38:43 UTC  CROP  X02 X02_c01.jpg scan_box=1100,1866,1238,1965 size=700x502 on=G03
2026-12-02 12:38:44 UTC  CROP  X03 X03_c01.jpg scan_box=341,1656,480,1773 size=700x589 on=G03
2026-12-02 12:39:48 UTC  READINGS  places=15 letters=30 seen_sha256=4e0bd3651f2b69961cd288cda8cfab4ceba1a40ed2910be60444573be76ef5fe
2026-12-02 12:41:32 UTC  CROP  X01 X01_c02.jpg scan_box=1239,884,1399,971 size=700x381 on=G02
2026-12-02 12:44:10 UTC  APPLY  places=15 changed=5 page_sha256=cfe7a4c2b65477b174427a910f790c0f0e0ff1faa74358ec54fc025984dc6043 answers_sha256=946470f2a5864fd497076b86d681ad19e2606e1cc35d0d3980fbf3a9c8ac1864 unknown_commands=0
2026-12-02 12:44:10 UTC  DONE  all conditions hold
2026-12-02 12:52:34 UTC  DONE  all conditions hold
```
