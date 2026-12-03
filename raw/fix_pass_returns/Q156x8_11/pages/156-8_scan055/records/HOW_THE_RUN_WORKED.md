# How the run worked: Q156x8_11_156-8_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_11_156-8_055

Page: cote 156-8, scan 55. Written by tools/done.py from out/progress.log, 2026-12-03 14:22:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:08:28 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=19
2026-12-03 14:10:17 UTC  CROP  P01 P01_c01.jpg scan_box=670,60,1133,139 size=700x119
2026-12-03 14:10:17 UTC  CROP  P04 P04_c01.jpg scan_box=788,343,1025,416 size=700x216
2026-12-03 14:10:17 UTC  CROP  P06 P06_c01.jpg scan_box=813,639,1004,732 size=700x341
2026-12-03 14:10:17 UTC  CROP  P07 P07_c01.jpg scan_box=457,802,639,906 size=700x400
2026-12-03 14:10:17 UTC  CROP  P07 P07_c02.jpg scan_box=1147,760,1369,847 size=700x274
2026-12-03 14:10:17 UTC  CROP  P08 P08_c01.jpg scan_box=1137,880,1446,977 size=700x220
2026-12-03 14:10:18 UTC  CROP  P11 P11_c01.jpg scan_box=766,1185,1072,1288 size=700x236
2026-12-03 14:10:18 UTC  CROP  P12 P12_c01.jpg scan_box=622,1384,723,1464 size=700x554
2026-12-03 14:10:18 UTC  CROP  P12 P12_c02.jpg scan_box=1047,1376,1212,1472 size=700x407
2026-12-03 14:10:18 UTC  CROP  P13 P13_c01.jpg scan_box=431,1593,722,1684 size=700x219
2026-12-03 14:10:18 UTC  CROP  P14 P14_c01.jpg scan_box=1463,1550,1532,1617 size=700x680
2026-12-03 14:10:18 UTC  CROP  P16 P16_c01.jpg scan_box=819,1745,975,1842 size=700x435
2026-12-03 14:10:19 UTC  CROP  P17 P17_c01.jpg scan_box=904,1866,1077,1975 size=700x441
2026-12-03 14:10:19 UTC  CROP  P18 P18_c01.jpg scan_box=559,2135,813,2240 size=700x289
2026-12-03 14:10:19 UTC  CROP  P20 P20_c01.jpg scan_box=19,1017,331,1321 size=700x682 on=page.jpg
2026-12-03 14:10:19 UTC  CROP  P21 P21_c01.jpg scan_box=35,1611,310,1993 size=504x700
2026-12-03 14:10:19 UTC  CROP  P23 P23_c01.jpg scan_box=25,1986,334,2258 size=700x616
2026-12-03 14:10:19 UTC  CROP  P24 P24_c01.jpg scan_box=25,1771,220,1976 size=666x700
2026-12-03 14:11:54 UTC  CROP  P23 P23_c02.jpg scan_box=11,1336,479,1831 size=662x700 on=page.jpg
2026-12-03 14:11:54 UTC  CROP  P24 P24_c02.jpg scan_box=11,1974,423,2298 size=700x550 on=page.jpg
2026-12-03 14:12:39 UTC  READINGS  places=16 letters=31 seen_sha256=5f71255d2361b0091433523edfb40a6e90e11fd9a18c0a9436b36b5a91ee6df1
2026-12-03 14:15:04 UTC  CROP  P21 P21_c02.jpg scan_box=28,1042,307,1325 size=690x700 on=G02
2026-12-03 14:17:32 UTC  APPLY  places=16 changed=11 page_sha256=6dffd0a88a9df91444b3fc6cb45d224b336a580c14f6ca621a1550056bdb72f5 answers_sha256=2659fbf55230e4971e7f4474e34b4080464ec8cc26d6018791c99f264b67032e unknown_commands=0
2026-12-03 14:17:32 UTC  DONE  all conditions hold
2026-12-03 14:22:51 UTC  APPLY  places=16 changed=12 page_sha256=14034448235758b6ae3adb719698ceed4def4df8420c9889c9c96adb6c53dfac answers_sha256=ecb18117a4091f898bb090f36b86908332bcbfc66517def18f8145bd06ddb1b2 unknown_commands=0
2026-12-03 14:22:51 UTC  DONE  all conditions hold
```
