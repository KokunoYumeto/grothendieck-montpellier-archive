# How the run worked: P79_34_79_294

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_34_79_294

Page: cote 79, scan 294. Written by tools/done.py from out/progress.log, 2026-12-02 08:16:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:41:24 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=15
2026-12-01 18:42:20 UTC  CROP  P01 P01_c01.jpg scan_box=555,69,1054,273 size=700x286
2026-12-01 18:42:21 UTC  CROP  P01 P01_c02.jpg scan_box=864,271,1183,388 size=700x257
2026-12-01 18:42:21 UTC  CROP  P03 P03_c01.jpg scan_box=588,573,860,688 size=700x296
2026-12-01 18:42:22 UTC  CROP  P04 P04_c01.jpg scan_box=1124,505,1639,689 size=700x250 on=page.jpg
2026-12-01 18:42:22 UTC  CROP  P08 P08_c01.jpg scan_box=534,1196,677,1298 size=700x499
2026-12-01 18:42:22 UTC  CROP  P11 P11_c01.jpg scan_box=307,1408,853,1541 size=700x171
2026-12-01 18:42:23 UTC  CROP  P11 P11_c02.jpg scan_box=311,1509,986,1642 size=700x138
2026-12-01 18:42:23 UTC  CROP  P12 P12_c01.jpg scan_box=1120,1445,1656,1572 size=700x166
2026-12-01 18:42:24 UTC  CROP  P14 P14_c01.jpg scan_box=772,1770,1128,1914 size=700x283
2026-12-01 18:42:25 UTC  CROP  P14 P14_c02.jpg scan_box=672,1891,1332,2019 size=700x136
2026-12-01 18:42:26 UTC  CROP  P15 P15_c01.jpg scan_box=182,2139,551,2293 size=700x292
2026-12-01 18:42:27 UTC  CROP  P15 P15_c02.jpg scan_box=654,2125,750,2289 size=410x700
2026-12-01 18:42:27 UTC  CROP  P06 P06_c01.jpg scan_box=485,976,841,1119 size=700x281
2026-12-01 18:42:28 UTC  CROP  P06 P06_c02.jpg scan_box=1002,938,1328,1061 size=700x264
2026-12-01 18:43:30 UTC  CROP  P10 P10_c01.jpg scan_box=543,1303,821,1405 size=700x257
2026-12-02 07:58:39 UTC  READINGS  places=8 letters=16 seen_sha256=834229cc7da22aad5fef5d8b346e7370f4cbd9dfe4702c5aa0f9824c9f131a52
2026-12-02 08:00:38 UTC  APPLY  places=8 changed=5 page_sha256=cb22483ed3e69a196559989576b37e294ed0b78e31c2ad4230579f8ac1960bdf answers_sha256=5f24f16ddf7ee15f0ae4c6ae9f2099988f57b00bbe6b7862523926a2a925d50d unknown_commands=0
2026-12-02 08:00:38 UTC  DONE  all conditions hold
2026-12-02 08:16:20 UTC  DONE  all conditions hold
```
