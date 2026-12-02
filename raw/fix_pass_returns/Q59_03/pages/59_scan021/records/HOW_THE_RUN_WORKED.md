# How the run worked: Q59_03_59_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q59_03_59_021

Page: cote 59, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 13:13:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:51:29 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=19
2026-12-02 12:52:37 UTC  CROP  P03 P03_c01.jpg scan_box=685,395,783,458 size=700x450
2026-12-02 12:52:37 UTC  CROP  P04 P04_c01.jpg scan_box=532,532,809,596 size=700x162
2026-12-02 12:52:37 UTC  CROP  P05 P05_c01.jpg scan_box=219,655,497,721 size=700x166
2026-12-02 12:52:37 UTC  CROP  P06 P06_c01.jpg scan_box=870,643,971,716 size=700x506
2026-12-02 12:52:37 UTC  CROP  P07 P07_c01.jpg scan_box=224,738,394,807 size=700x284
2026-12-02 12:52:38 UTC  CROP  P08 P08_c01.jpg scan_box=1010,816,1234,887 size=700x222
2026-12-02 12:52:38 UTC  CROP  P09 P09_c01.jpg scan_box=574,978,1036,1076 size=700x148
2026-12-02 12:52:38 UTC  CROP  P11 P11_c01.jpg scan_box=866,1232,1049,1308 size=700x291
2026-12-02 12:52:38 UTC  CROP  P12 P12_c01.jpg scan_box=1101,1238,1266,1304 size=700x280
2026-12-02 12:52:39 UTC  CROP  P14 P14_c01.jpg scan_box=236,1272,632,1390 size=700x209
2026-12-02 12:52:39 UTC  CROP  P15 P15_c01.jpg scan_box=891,1305,1333,1443 size=700x219
2026-12-02 12:52:39 UTC  CROP  P16 P16_c01.jpg scan_box=223,1424,583,1518 size=700x183
2026-12-02 12:52:39 UTC  CROP  P17 P17_c01.jpg scan_box=563,1464,723,1560 size=700x420
2026-12-02 12:52:40 UTC  CROP  P17 P17_c02.jpg scan_box=954,1422,1432,1563 size=700x206
2026-12-02 12:52:40 UTC  CROP  P18 P18_c01.jpg scan_box=660,1648,1030,1774 size=700x238
2026-12-02 12:52:40 UTC  CROP  P18 P18_c02.jpg scan_box=1026,1637,1443,1773 size=700x228
2026-12-02 12:52:40 UTC  CROP  P19 P19_c01.jpg scan_box=617,1797,1357,2085 size=700x272
2026-12-02 12:52:41 UTC  CROP  P20 P20_c01.jpg scan_box=1258,1089,1660,1263 size=700x303 on=G03
2026-12-02 12:53:58 UTC  READINGS  places=16 letters=32 seen_sha256=b062ac221cfeb5e074f3bf77c86e1b12fe035fd739067634bcde569973187a54
2026-12-02 12:56:58 UTC  APPLY  places=16 changed=6 page_sha256=b7fc77e99efe4b4df41fc6368ec9d94d945456c0704da8dc59457b571c63d367 answers_sha256=2694553f0c8434c2245f4565b13c215c3a1aaa37805c117e1c8cecba39fb70b5 unknown_commands=0
2026-12-02 12:56:58 UTC  DONE  all conditions hold
2026-12-02 13:13:43 UTC  DONE  all conditions hold
```
