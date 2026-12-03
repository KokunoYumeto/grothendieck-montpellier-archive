# How the run worked: Q137_16_137_076

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_16_137_076

Page: cote 137, scan 76. Written by tools/done.py from out/progress.log, 2026-12-03 12:05:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:55:57 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=14
2026-12-03 11:57:40 UTC  CROP  P01 P01_c01.jpg scan_box=1149,58,1426,144 size=700x217
2026-12-03 11:57:40 UTC  CROP  P02 P02_c01.jpg scan_box=697,138,844,254 size=700x552
2026-12-03 11:57:40 UTC  CROP  P03 P03_c01.jpg scan_box=666,252,875,334 size=700x275
2026-12-03 11:57:40 UTC  CROP  P04 P04_c01.jpg scan_box=647,375,787,450 size=700x375
2026-12-03 11:57:40 UTC  CROP  P06 P06_c01.jpg scan_box=562,531,622,584 size=700x618
2026-12-03 11:57:41 UTC  CROP  P07 P07_c01.jpg scan_box=276,600,598,697 size=700x211
2026-12-03 11:57:41 UTC  CROP  P07 P07_c02.jpg scan_box=778,606,1071,730 size=700x296
2026-12-03 11:57:41 UTC  CROP  P08 P08_c01.jpg scan_box=707,751,895,837 size=700x320
2026-12-03 11:57:41 UTC  CROP  P09 P09_c01.jpg scan_box=1309,755,1521,853 size=700x324
2026-12-03 11:57:41 UTC  CROP  P11 P11_c01.jpg scan_box=964,971,1052,1037 size=700x525
2026-12-03 11:57:41 UTC  CROP  P12 P12_c01.jpg scan_box=1063,960,1208,1035 size=700x362
2026-12-03 11:57:42 UTC  CROP  P13 P13_c01.jpg scan_box=304,1052,748,1126 size=700x117
2026-12-03 11:57:42 UTC  CROP  P14 P14_c01.jpg scan_box=731,1940,1295,2228 size=700x357
2026-12-03 11:57:42 UTC  CROP  P15 P15_c01.jpg scan_box=92,566,315,885 size=489x700 on=page.jpg
2026-12-03 11:57:42 UTC  CROP  P15 P15_c02.jpg scan_box=92,881,315,1207 size=479x700 on=page.jpg
2026-12-03 12:00:47 UTC  READINGS  places=13 letters=22 seen_sha256=3977cce84e6a1b03ce85bfdb86b8f3e2afa1df310a3a4f18937fa0b8c8caf424
2026-12-03 12:02:32 UTC  CROP  P02 P02_c02.jpg scan_box=462,147,521,222 size=551x700
2026-12-03 12:02:32 UTC  CROP  P04 P04_c02.jpg scan_box=473,391,518,438 size=670x700
2026-12-03 12:02:32 UTC  CROP  P07 P07_c03.jpg scan_box=443,601,775,683 size=700x173
2026-12-03 12:02:32 UTC  CROP  X01 X01_c01.jpg scan_box=1096,850,1339,926 size=700x219 on=G03
2026-12-03 12:05:27 UTC  APPLY  places=13 changed=13 page_sha256=a38f14305551b970f93a022542d9bdb5850ac8e083e84b9dac1804ad05b24427 answers_sha256=298bcd19ff4eaa323d0fd54be680a4bc86ca7fe72bf952d869b50a4ea0b913d9 unknown_commands=0
2026-12-03 12:05:28 UTC  DONE  all conditions hold
```
