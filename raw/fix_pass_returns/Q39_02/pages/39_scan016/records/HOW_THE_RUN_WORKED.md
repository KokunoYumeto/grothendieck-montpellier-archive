# How the run worked: Q39_02_39_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q39_02_39_016

Page: cote 39, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 10:07:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:59:47 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=32
2026-12-02 10:00:30 UTC  CROP  P01 P01_c01.jpg scan_box=852,115,1104,219 size=700x289
2026-12-02 10:00:30 UTC  CROP  P04 P04_c01.jpg scan_box=661,348,753,455 size=602x700
2026-12-02 10:00:30 UTC  CROP  P06 P06_c01.jpg scan_box=1266,441,1470,522 size=700x278
2026-12-02 10:00:30 UTC  CROP  P07 P07_c01.jpg scan_box=368,644,611,722 size=700x225
2026-12-02 10:00:30 UTC  CROP  P11 P11_c01.jpg scan_box=760,778,1034,888 size=700x281
2026-12-02 10:00:30 UTC  CROP  P12 P12_c01.jpg scan_box=1165,759,1346,881 size=700x472
2026-12-02 10:00:30 UTC  CROP  P13 P13_c01.jpg scan_box=1306,796,1468,884 size=700x380
2026-12-02 10:00:31 UTC  CROP  P14 P14_c01.jpg scan_box=358,911,675,989 size=700x172
2026-12-02 10:00:31 UTC  CROP  P15 P15_c01.jpg scan_box=727,920,814,985 size=700x523
2026-12-02 10:00:31 UTC  CROP  P17 P17_c01.jpg scan_box=572,989,787,1070 size=700x264
2026-12-02 10:00:31 UTC  CROP  P21 P21_c01.jpg scan_box=301,1237,534,1321 size=700x252
2026-12-02 10:00:31 UTC  CROP  P23 P23_c01.jpg scan_box=180,1323,715,1440 size=700x153
2026-12-02 10:00:31 UTC  CROP  P24 P24_c01.jpg scan_box=244,1491,485,1558 size=700x195
2026-12-02 10:00:31 UTC  CROP  P25 P25_c01.jpg scan_box=1222,1440,1611,1543 size=700x185
2026-12-02 10:00:32 UTC  CROP  P31 P31_c01.jpg scan_box=696,2265,1108,2333 size=700x116
2026-12-02 10:01:26 UTC  READINGS  places=15 letters=28 seen_sha256=6e51b95932c5a5a78d1c3a9a5a7ce8c31ec31b2099529cddbfee628c3ee4dea2
2026-12-02 10:03:15 UTC  CROP  X01 X01_c01.jpg scan_box=1201,1287,1463,1358 size=700x190 on=G03
2026-12-02 10:03:15 UTC  CROP  P23 P23_c02.jpg scan_box=644,1345,1001,1421 size=700x149
2026-12-02 10:04:38 UTC  APPLY  places=15 changed=6 page_sha256=210bda1ba47771351dfd72d09b4bc3cc279bb8ca4a091eafdd51851f0087308a answers_sha256=f198f1d8aa13302f5c66283399c9232ca7b0bb100ad4a089e1d40f284323cc47 unknown_commands=0
2026-12-02 10:04:38 UTC  DONE  all conditions hold
2026-12-02 10:07:26 UTC  DONE  all conditions hold
```
