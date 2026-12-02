# How the run worked: Q84_08_84_093

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_08_84_093

Page: cote 84, scan 93. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 12 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:27:36 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=19
2026-12-02 11:29:31 UTC  CROP  P03 P03_c01.jpg scan_box=1130,16,1672,151 size=700x174
2026-12-02 11:29:31 UTC  CROP  P04 P04_c01.jpg scan_box=839,141,918,203 size=700x549
2026-12-02 11:29:31 UTC  CROP  P05 P05_c01.jpg scan_box=938,144,1004,211 size=690x700
2026-12-02 11:29:31 UTC  CROP  P06 P06_c01.jpg scan_box=1007,143,1095,203 size=700x477
2026-12-02 11:29:31 UTC  CROP  P08 P08_c01.jpg scan_box=211,256,840,584 size=700x365
2026-12-02 11:29:32 UTC  CROP  P08 P08_c02.jpg scan_box=982,412,1399,709 size=700x499
2026-12-02 11:29:32 UTC  CROP  P09 P09_c01.jpg scan_box=241,766,958,861 size=700x93
2026-12-02 11:29:32 UTC  CROP  P10 P10_c01.jpg scan_box=1115,830,1675,931 size=700x126
2026-12-02 11:29:32 UTC  CROP  P11 P11_c01.jpg scan_box=737,975,1092,1052 size=700x152 on=G04
2026-12-02 11:29:32 UTC  CROP  P11 P11_c02.jpg scan_box=1339,947,1669,1034 size=700x185 on=G04
2026-12-02 11:29:33 UTC  CROP  P12 P12_c01.jpg scan_box=1093,1071,1621,1217 size=700x194
2026-12-02 11:29:33 UTC  CROP  P13 P13_c01.jpg scan_box=527,1314,922,1411 size=700x172
2026-12-02 11:29:33 UTC  CROP  P14 P14_c01.jpg scan_box=1398,1305,1643,1482 size=700x506
2026-12-02 11:29:33 UTC  CROP  P15 P15_c01.jpg scan_box=589,1530,1126,1627 size=700x126
2026-12-02 11:29:34 UTC  CROP  P16 P16_c01.jpg scan_box=236,1669,420,1768 size=700x377
2026-12-02 11:29:34 UTC  CROP  P17 P17_c01.jpg scan_box=486,1677,810,1874 size=700x426
2026-12-02 11:29:34 UTC  CROP  P17 P17_c02.jpg scan_box=827,1637,1470,1858 size=700x241
2026-12-02 11:29:34 UTC  CROP  P18 P18_c01.jpg scan_box=221,1899,356,1995 size=700x498
2026-12-02 11:29:35 UTC  CROP  P19 P19_c01.jpg scan_box=534,1879,1302,2049 size=700x155
2026-12-02 11:31:17 UTC  READINGS  places=19 letters=38 seen_sha256=28d4eeb4120a32d9d767cd57ad590231e0c972f01ac583db35c3e6461c98c8e4
2026-12-02 11:32:54 UTC  CROP  P10 P10_c02.jpg scan_box=815,854,1028,936 size=700x269 on=G04
2026-12-02 11:32:54 UTC  CROP  P14 P14_c02.jpg scan_box=1277,1385,1533,1469 size=700x230 on=G06
2026-12-02 11:34:47 UTC  APPLY  places=19 changed=4 page_sha256=414c46f5e008cf80608d6dd825a20e49ea258f3f7d3f2d99461a2691530cd13e answers_sha256=9b55ff69b0db9d0a6b965d77a84e1d2fcef4c4b593100b058ee74adb6e53b8bf unknown_commands=0
2026-12-02 11:34:48 UTC  DONE  all conditions hold
2026-12-02 11:42:44 UTC  APPLY  places=19 changed=4 page_sha256=12de57e54ba61b3e6f63ea2666fafdab26f8b4f7d6a20eb8fa92b06de3f6d1df answers_sha256=f774ac66b1620599cfc2a279ce18b80ae4433da122dae038ad401661248c6587 unknown_commands=0
2026-12-02 11:42:44 UTC  DONE  all conditions hold
2026-12-02 12:04:19 UTC  DONE  all conditions hold
2026-12-02 12:05:22 UTC  DONE  all conditions hold
```
