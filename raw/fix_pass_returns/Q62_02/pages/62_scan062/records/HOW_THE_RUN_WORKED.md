# How the run worked: Q62_02_62_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_02_62_062

Page: cote 62, scan 62. Written by tools/done.py from out/progress.log, 2026-12-02 09:46:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 17 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:15:48 UTC  PLACES  places=24 pictures=6 his=0 placed_by_map=30
2026-12-02 09:16:59 UTC  CROP  P01 P01_c01.jpg scan_box=119,32,255,105 size=700x376
2026-12-02 09:16:59 UTC  CROP  P02 P02_c01.jpg scan_box=389,42,470,119 size=700x665
2026-12-02 09:16:59 UTC  CROP  P03 P03_c01.jpg scan_box=464,201,547,265 size=700x540
2026-12-02 09:16:59 UTC  CROP  P04 P04_c01.jpg scan_box=779,207,1222,277 size=700x111
2026-12-02 09:16:59 UTC  CROP  P05 P05_c01.jpg scan_box=1217,199,1357,277 size=700x390
2026-12-02 09:17:00 UTC  CROP  P08 P08_c01.jpg scan_box=1513,452,1612,519 size=700x474
2026-12-02 09:17:00 UTC  CROP  P10 P10_c01.jpg scan_box=491,607,595,713 size=687x700
2026-12-02 09:17:00 UTC  CROP  P10 P10_c02.jpg scan_box=725,637,1049,754 size=700x253
2026-12-02 09:17:00 UTC  CROP  P11 P11_c01.jpg scan_box=629,799,1043,913 size=700x193 on=G03
2026-12-02 09:17:00 UTC  CROP  P11 P11_c02.jpg scan_box=1172,851,1554,945 size=700x172 on=G03
2026-12-02 09:17:00 UTC  CROP  P13 P13_c01.jpg scan_box=394,1209,801,1292 size=700x143
2026-12-02 09:17:00 UTC  CROP  P13 P13_c02.jpg scan_box=864,1233,1065,1310 size=700x268
2026-12-02 09:17:01 UTC  CROP  P16 P16_c01.jpg scan_box=1180,1351,1547,1425 size=700x141
2026-12-02 09:17:01 UTC  CROP  P17 P17_c01.jpg scan_box=407,1406,573,1466 size=700x253
2026-12-02 09:17:01 UTC  CROP  P18 P18_c01.jpg scan_box=603,1441,905,1532 size=700x211
2026-12-02 09:17:01 UTC  CROP  P18 P18_c02.jpg scan_box=602,1516,859,1593 size=700x210 on=G05
2026-12-02 09:17:01 UTC  CROP  P19 P19_c01.jpg scan_box=245,1613,363,1692 size=700x469
2026-12-02 09:17:01 UTC  CROP  P20 P20_c01.jpg scan_box=930,1644,1014,1724 size=700x667
2026-12-02 09:17:02 UTC  CROP  P21 P21_c01.jpg scan_box=1198,1658,1413,1730 size=700x234
2026-12-02 09:17:02 UTC  CROP  P22 P22_c01.jpg scan_box=174,1697,327,1787 size=700x412
2026-12-02 09:17:02 UTC  CROP  P23 P23_c01.jpg scan_box=861,1730,938,1806 size=700x691
2026-12-02 09:17:02 UTC  CROP  P24 P24_c01.jpg scan_box=1116,1731,1287,1806 size=700x307
2026-12-02 09:17:02 UTC  CROP  P25 P25_c01.jpg scan_box=1362,1751,1434,1820 size=700x671
2026-12-02 09:17:02 UTC  CROP  P26 P26_c01.jpg scan_box=372,1756,787,1840 size=700x142
2026-12-02 09:17:03 UTC  CROP  P27 P27_c01.jpg scan_box=166,1824,255,1908 size=700x661
2026-12-02 09:17:03 UTC  CROP  P28 P28_c01.jpg scan_box=609,1895,862,2007 size=700x310
2026-12-02 09:17:03 UTC  CROP  P29 P29_c01.jpg scan_box=869,1999,956,2082 size=700x668
2026-12-02 09:17:03 UTC  CROP  P30 P30_c01.jpg scan_box=689,2037,1143,2137 size=700x154
2026-12-02 09:17:03 UTC  CROP  P30 P30_c02.jpg scan_box=1335,2045,1553,2129 size=700x270 on=G05
2026-12-02 09:18:37 UTC  READINGS  places=24 letters=48 seen_sha256=bf959281148dd5b05edaa85dc18370b2684f364ef4e0253caa2f6e2f1c266e9a
2026-12-02 09:21:53 UTC  APPLY  places=24 changed=10 page_sha256=d7307381d7547df9fe238ccb956b7008d1001b07d64d2830e39d371ad6e219f5 answers_sha256=e9f65890e969835563ddef050cea9b7d033eb9b870f915d6c6b94537bd27ee95 unknown_commands=0
2026-12-02 09:21:53 UTC  DONE  all conditions hold
2026-12-02 09:46:37 UTC  DONE  all conditions hold
```
