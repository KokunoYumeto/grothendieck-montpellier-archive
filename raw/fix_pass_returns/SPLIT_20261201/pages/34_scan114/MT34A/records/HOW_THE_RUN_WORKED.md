# How the run worked: MT34A_34_114

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run MT34A_34_114

Page: cote 34, scan 114. Written by tools/done.py from out/progress.log, 2026-12-01 14:48:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 14:15:59 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=17
2026-12-01 14:16:19 UTC  CROP  P02 P02_c01.jpg scan_box=889,135,1179,190 size=700x133
2026-12-01 14:16:19 UTC  CROP  P03 P03_c01.jpg scan_box=598,218,884,297 size=700x193
2026-12-01 14:16:20 UTC  CROP  P03 P03_c02.jpg scan_box=1133,214,1420,292 size=700x190
2026-12-01 14:16:20 UTC  CROP  P04 P04_c01.jpg scan_box=252,417,486,491 size=700x221
2026-12-01 14:16:21 UTC  CROP  P05 P05_c01.jpg scan_box=531,490,1012,580 size=700x131
2026-12-01 14:16:21 UTC  CROP  P05 P05_c02.jpg scan_box=1013,486,1598,576 size=700x108
2026-12-01 14:16:22 UTC  CROP  P06 P06_c01.jpg scan_box=478,611,576,678 size=700x479
2026-12-01 14:16:22 UTC  CROP  P09 P09_c01.jpg scan_box=1303,686,1569,751 size=700x171
2026-12-01 14:16:23 UTC  CROP  P10 P10_c01.jpg scan_box=281,799,710,869 size=700x114
2026-12-01 14:16:23 UTC  CROP  P14 P14_c01.jpg scan_box=706,860,988,946 size=700x213
2026-12-01 14:16:24 UTC  CROP  P19 P19_c01.jpg scan_box=1406,997,1670,1073 size=700x202
2026-12-01 14:16:24 UTC  CROP  P21 P21_c01.jpg scan_box=1044,1061,1613,1134 size=700x90
2026-12-01 14:16:25 UTC  CROP  P22 P22_c01.jpg scan_box=1303,1131,1507,1198 size=700x230
2026-12-01 14:16:26 UTC  CROP  P23 P23_c01.jpg scan_box=1488,1128,1619,1186 size=700x310
2026-12-01 14:16:38 UTC  CROP  P25 P25_c01.jpg scan_box=1061,1199,1268,1265 size=700x223
2026-12-01 14:16:39 UTC  CROP  P26 P26_c01.jpg scan_box=773,1295,1037,1365 size=700x186
2026-12-01 14:16:40 UTC  CROP  P31 P31_c01.jpg scan_box=554,1708,854,1836 size=700x299
2026-12-01 14:16:40 UTC  CROP  P31 P31_c02.jpg scan_box=893,1698,1308,1805 size=700x180
2026-12-01 14:16:41 UTC  CROP  P31 P31_c03.jpg scan_box=316,1724,458,1797 size=700x360
2026-12-01 14:16:41 UTC  CROP  P32 P32_c01.jpg scan_box=510,1819,813,1917 size=700x226
2026-12-01 14:16:42 UTC  CROP  P34 P34_c01.jpg scan_box=515,1902,638,1976 size=700x421
2026-12-01 14:17:11 UTC  READINGS  places=17 letters=32 seen_sha256=0068bc6d11552df3dffaa2b3fe8c9751a314b696bbdbe63704c8432934bd421c
2026-12-01 14:17:31 UTC  CROP  P21 P21_c02.jpg scan_box=301,1075,825,1157 size=700x110
2026-12-01 14:17:31 UTC  CROP  P21 P21_c03.jpg scan_box=1174,1031,1625,1143 size=700x174
2026-12-01 14:17:32 UTC  CROP  P10 P10_c02.jpg scan_box=277,803,349,869 size=700x642
2026-12-01 14:17:33 UTC  CROP  P04 P04_c02.jpg scan_box=255,427,477,487 size=700x189
2026-12-01 14:18:37 UTC  APPLY  places=17 changed=10 page_sha256=7c3bdc9dd30d8bfa2dc5651686790a1b277f548acaec20770218e49895af0bdf answers_sha256=405555cd2d2e5cd02369b1e94eac5d3c9221b844b7feefe10dfb2faffc4985cf unknown_commands=0
2026-12-01 14:18:38 UTC  DONE  all conditions hold
2026-12-01 14:47:51 UTC  APPLY  places=17 changed=10 page_sha256=7c3bdc9dd30d8bfa2dc5651686790a1b277f548acaec20770218e49895af0bdf answers_sha256=dc07de4869b2280b50f7700700a7ff6bb0ab431bec85058763346456f4a49280 unknown_commands=0
2026-12-01 14:47:51 UTC  DONE  all conditions hold
2026-12-01 14:48:07 UTC  DONE  all conditions hold
```
