# How the run worked: Q85_16_85_087

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_16_85_087

Page: cote 85, scan 87. Written by tools/done.py from out/progress.log, 2026-12-02 12:07:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 7 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:39:14 UTC  PLACES  places=19 pictures=7 his=0 placed_by_map=19
2026-12-02 11:41:02 UTC  CROP  P01 P01_c01.jpg scan_box=627,59,905,151 size=700x232
2026-12-02 11:41:02 UTC  CROP  P02 P02_c01.jpg scan_box=1068,59,1177,147 size=700x565
2026-12-02 11:41:03 UTC  CROP  P03 P03_c01.jpg scan_box=942,233,1281,380 size=700x304
2026-12-02 11:41:03 UTC  CROP  P03 P03_c02.jpg scan_box=490,360,869,489 size=700x238
2026-12-02 11:41:03 UTC  CROP  P04 P04_c01.jpg scan_box=276,690,567,814 size=700x298
2026-12-02 11:41:03 UTC  CROP  P05 P05_c01.jpg scan_box=1171,685,1286,781 size=700x584
2026-12-02 11:41:03 UTC  CROP  P06 P06_c01.jpg scan_box=1368,650,1672,770 size=700x276 on=page.jpg
2026-12-02 11:41:04 UTC  CROP  P08 P08_c01.jpg scan_box=526,863,750,971 size=700x338
2026-12-02 11:41:04 UTC  CROP  P09 P09_c01.jpg scan_box=919,903,1072,954 size=700x233
2026-12-02 11:41:04 UTC  CROP  P10 P10_c01.jpg scan_box=289,966,409,1066 size=700x583
2026-12-02 11:41:04 UTC  CROP  P11 P11_c01.jpg scan_box=617,1050,725,1155 size=700x681
2026-12-02 11:41:04 UTC  CROP  P11 P11_c02.jpg scan_box=1052,1042,1210,1135 size=700x412
2026-12-02 11:41:05 UTC  CROP  P12 P12_c01.jpg scan_box=592,1187,854,1378 size=700x510
2026-12-02 11:41:05 UTC  CROP  P12 P12_c02.jpg scan_box=1174,1127,1416,1246 size=700x344
2026-12-02 11:41:05 UTC  CROP  P13 P13_c01.jpg scan_box=1061,1332,1358,1437 size=700x247
2026-12-02 11:41:05 UTC  CROP  P15 P15_c01.jpg scan_box=928,1470,1305,1544 size=700x137
2026-12-02 11:41:05 UTC  CROP  P16 P16_c01.jpg scan_box=844,1577,989,1674 size=700x468
2026-12-02 11:41:06 UTC  CROP  P17 P17_c01.jpg scan_box=564,1673,1155,1848 size=700x207
2026-12-02 11:41:06 UTC  CROP  P17 P17_c02.jpg scan_box=1304,1724,1620,2008 size=700x629 on=page.jpg
2026-12-02 11:41:06 UTC  CROP  P18 P18_c01.jpg scan_box=1060,2131,1255,2192 size=700x219
2026-12-02 11:41:06 UTC  CROP  P19 P19_c01.jpg scan_box=949,2152,1185,2216 size=700x190
2026-12-02 11:41:06 UTC  CROP  P20 P20_c01.jpg scan_box=23,35,116,120 size=700x640 on=page.jpg
2026-12-02 11:41:06 UTC  CROP  P21 P21_c01.jpg scan_box=41,317,329,583 size=700x647
2026-12-02 11:42:22 UTC  READINGS  places=19 letters=38 seen_sha256=baf7ff6803dd37ab8b6603a61b3af2fee43d82b1058ffd2cb32bfe91973643de
2026-12-02 11:43:23 UTC  CROP  P20 P20_c02.jpg scan_box=54,2215,234,2303 size=700x342 on=G06
2026-12-02 11:43:24 UTC  CROP  X01 X01_c01.jpg scan_box=801,2137,896,2172 size=700x258 on=G06
2026-12-02 11:45:00 UTC  APPLY  places=19 changed=8 page_sha256=145bd4fe8249d99feb37cfbb15f35a6ec6cd2ceac77bd2e90361b5d9638d603e answers_sha256=ecbc84e320ae36fe426ac81aa9d829a0bab6c5dfacc07021c90d60d6f1e39b5b unknown_commands=0
2026-12-02 11:45:00 UTC  DONE  all conditions hold
2026-12-02 12:06:38 UTC  APPLY  places=19 changed=8 page_sha256=145bd4fe8249d99feb37cfbb15f35a6ec6cd2ceac77bd2e90361b5d9638d603e answers_sha256=114371e7dec98b05ea220a7e1ad9bc3689880729bc9137152bc36521c4b9d04a unknown_commands=0
2026-12-02 12:06:38 UTC  DONE  all conditions hold
2026-12-02 12:07:18 UTC  DONE  all conditions hold
```
