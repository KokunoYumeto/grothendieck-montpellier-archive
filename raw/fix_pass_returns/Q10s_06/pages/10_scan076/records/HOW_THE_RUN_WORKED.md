# How the run worked: Q10s_06_10_076

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_06_10_076

Page: cote 10, scan 76. Written by tools/done.py from out/progress.log, 2026-12-02 15:55:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 9 |
| open | 11 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 8 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 11 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:48:29 UTC  PLACES  places=21 pictures=6 his=1 placed_by_map=60
2026-12-02 15:49:30 UTC  CROP  P04 P04_c01.jpg scan_box=1178,128,1301,185 size=700x324
2026-12-02 15:49:30 UTC  CROP  P08 P08_c01.jpg scan_box=606,249,853,312 size=700x179
2026-12-02 15:49:30 UTC  CROP  P10 P10_c01.jpg scan_box=1008,241,1329,320 size=700x172
2026-12-02 15:49:30 UTC  CROP  P11 P11_c01.jpg scan_box=425,318,670,397 size=700x226
2026-12-02 15:49:30 UTC  CROP  P17 P17_c01.jpg scan_box=1429,468,1552,521 size=700x302
2026-12-02 15:49:30 UTC  CROP  P19 P19_c01.jpg scan_box=1081,534,1305,583 size=700x153
2026-12-02 15:49:31 UTC  CROP  P20 P20_c01.jpg scan_box=317,583,451,665 size=700x428
2026-12-02 15:49:31 UTC  CROP  P22 P22_c01.jpg scan_box=688,569,1531,618 size=700x41
2026-12-02 15:49:31 UTC  CROP  P23 P23_c01.jpg scan_box=1154,602,1278,666 size=700x361
2026-12-02 15:49:31 UTC  CROP  P26 P26_c01.jpg scan_box=838,662,1056,732 size=700x225
2026-12-02 15:49:31 UTC  CROP  P32 P32_c01.jpg scan_box=411,917,554,998 size=700x397
2026-12-02 15:49:32 UTC  CROP  P34 P34_c01.jpg scan_box=806,936,873,991 size=700x575
2026-12-02 15:49:32 UTC  CROP  P38 P38_c01.jpg scan_box=1283,1075,1486,1129 size=700x186
2026-12-02 15:49:32 UTC  CROP  P44 P44_c01.jpg scan_box=1302,1275,1507,1339 size=700x219
2026-12-02 15:49:32 UTC  CROP  P45 P45_c01.jpg scan_box=577,1344,629,1390 size=700x619
2026-12-02 15:49:32 UTC  CROP  P48 P48_c01.jpg scan_box=1257,1334,1360,1404 size=700x476
2026-12-02 15:49:32 UTC  CROP  P50 P50_c01.jpg scan_box=1199,1413,1251,1459 size=700x619
2026-12-02 15:49:33 UTC  CROP  P52 P52_c01.jpg scan_box=257,1736,360,1799 size=700x428
2026-12-02 15:49:33 UTC  CROP  P57 P57_c01.jpg scan_box=943,1803,1158,1872 size=700x225
2026-12-02 15:49:33 UTC  CROP  P58 P58_c01.jpg scan_box=328,1876,440,1936 size=700x375
2026-12-02 15:49:33 UTC  CROP  P59 P59_c01.jpg scan_box=1073,1880,1160,1941 size=700x491
2026-12-02 15:50:25 UTC  CROP  P22 P22_c02.jpg scan_box=790,565,1016,624 size=700x183
2026-12-02 15:51:18 UTC  READINGS  places=21 letters=22 seen_sha256=bcaac23cc443226e44ce6920e85c1cc9b3b5fef02c430379374bf3fe5ba099eb
2026-12-02 15:53:10 UTC  CROP  X01 X01_c01.jpg scan_box=644,1466,799,1534 size=700x307 on=G05
2026-12-02 15:53:39 UTC  CROP  P34 P34_c02.jpg scan_box=876,935,1039,996 size=700x262
2026-12-02 15:55:11 UTC  APPLY  places=21 changed=17 page_sha256=e3757da1c65abd6f5f773674451f660858c7e4f5fe949d57840ebebd1cab2c15 answers_sha256=279e53f5805e8686d0dc031124e1441f2487b7f0ff471dfe003c70ccbb1b016f unknown_commands=0
2026-12-02 15:55:12 UTC  DONE  all conditions hold
```
