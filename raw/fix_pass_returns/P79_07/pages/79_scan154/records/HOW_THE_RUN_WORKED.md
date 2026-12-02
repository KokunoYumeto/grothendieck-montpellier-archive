# How the run worked: P79_07_79_154

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_07_79_154

Page: cote 79, scan 154. Written by tools/done.py from out/progress.log, 2026-12-02 08:32:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:40:09 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=12
2026-12-01 18:41:19 UTC  CROP  P01 P01_c01.jpg scan_box=1158,184,1669,255 size=700x97
2026-12-01 18:41:20 UTC  CROP  P01 P01_c02.jpg scan_box=1035,251,1453,332 size=700x136
2026-12-01 18:41:21 UTC  CROP  P02 P02_c01.jpg scan_box=801,531,1035,628 size=700x290
2026-12-01 18:41:22 UTC  CROP  P02 P02_c02.jpg scan_box=1013,791,1223,982 size=700x637
2026-12-01 18:41:23 UTC  CROP  P03 P03_c01.jpg scan_box=1180,1117,1374,1189 size=700x260
2026-12-01 18:41:23 UTC  CROP  P04 P04_c01.jpg scan_box=800,1226,1224,1318 size=700x152
2026-12-01 18:41:24 UTC  CROP  P07 P07_c01.jpg scan_box=266,1475,798,1644 size=700x222
2026-12-01 18:41:24 UTC  CROP  P09 P09_c01.jpg scan_box=524,1585,803,1720 size=700x339
2026-12-01 18:41:24 UTC  CROP  P09 P09_c02.jpg scan_box=1106,1521,1566,1642 size=700x184
2026-12-01 18:41:25 UTC  CROP  P10 P10_c01.jpg scan_box=786,1739,1177,1846 size=700x192
2026-12-01 18:41:25 UTC  CROP  P12 P12_c01.jpg scan_box=504,2169,795,2252 size=700x200
2026-12-01 18:41:26 UTC  CROP  P12 P12_c02.jpg scan_box=1214,2133,1620,2231 size=700x169
2026-12-01 18:41:26 UTC  CROP  P13 P13_c01.jpg scan_box=272,2249,636,2345 size=700x185 on=G05
2026-12-01 18:41:27 UTC  CROP  P14 P14_c01.jpg scan_box=1000,2226,1253,2347 size=700x335 on=G05
2026-12-01 18:41:27 UTC  CROP  P15 P15_c01.jpg scan_box=1209,2228,1662,2347 size=700x184 on=G05
2026-12-01 18:42:04 UTC  CROP  P12 P12_c03.jpg scan_box=624,2249,914,2338 size=700x215
2026-12-01 18:42:06 UTC  CROP  P14 P14_c02.jpg scan_box=1186,2219,1265,2301 size=674x700 on=G05
2026-12-01 18:42:07 UTC  CROP  P15 P15_c02.jpg scan_box=1397,2268,1658,2351 size=700x223 on=G05
2026-12-01 18:42:54 UTC  READINGS  places=12 letters=21 seen_sha256=b0295df905290c40e0047efaf39c990cfaf1e34650b25a0eca7aa619ef8f06b3
2026-12-01 18:43:16 UTC  CROP  P13 P13_c02.jpg scan_box=272,1559,462,1638 size=700x291 on=G03
2026-12-02 07:59:41 UTC  APPLY  places=12 changed=4 page_sha256=2ff5c3b022abefbf6b81ab0d63035ae10cc7569992b218edc94b726e86566256 answers_sha256=cb632001e670e840e34df42d254fd120de0c82f08fd8be1139f352672bff44f3 unknown_commands=0
2026-12-02 07:59:41 UTC  DONE  all conditions hold
2026-12-02 08:28:31 UTC  APPLY  places=12 changed=4 page_sha256=2ff5c3b022abefbf6b81ab0d63035ae10cc7569992b218edc94b726e86566256 answers_sha256=b761cc947be4ddb13c012a22a71c365a6d037424e1d166792ee1143ac4e5fefa unknown_commands=0
2026-12-02 08:28:32 UTC  DONE  all conditions hold
2026-12-02 08:32:36 UTC  DONE  all conditions hold
```
