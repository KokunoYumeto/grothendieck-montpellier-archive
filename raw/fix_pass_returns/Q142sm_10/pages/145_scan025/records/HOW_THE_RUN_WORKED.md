# How the run worked: Q142sm_10_145_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142sm_10_145_025

Page: cote 145, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 15:59:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 4 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:49:46 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=32
2026-12-02 15:51:13 UTC  CROP  P09 P09_c01.jpg scan_box=569,612,797,729 size=700x359
2026-12-02 15:51:14 UTC  CROP  P10 P10_c01.jpg scan_box=1104,676,1564,807 size=700x199
2026-12-02 15:51:14 UTC  CROP  P11 P11_c01.jpg scan_box=832,799,1147,998 size=700x442
2026-12-02 15:51:14 UTC  CROP  P12 P12_c01.jpg scan_box=890,981,1035,1100 size=700x574
2026-12-02 15:51:15 UTC  CROP  P15 P15_c01.jpg scan_box=1050,1105,1417,1201 size=700x183
2026-12-02 15:51:15 UTC  CROP  P18 P18_c01.jpg scan_box=415,1345,796,1444 size=700x182
2026-12-02 15:51:16 UTC  CROP  P21 P21_c01.jpg scan_box=657,1538,787,1699 size=565x700
2026-12-02 15:51:16 UTC  CROP  P22 P22_c01.jpg scan_box=267,1726,421,1842 size=700x527
2026-12-02 15:51:17 UTC  CROP  P24 P24_c01.jpg scan_box=734,1828,1198,2002 size=700x262 on=G06
2026-12-02 15:51:17 UTC  CROP  P24 P24_c02.jpg scan_box=1190,1806,1515,1919 size=700x243 on=G06
2026-12-02 15:51:18 UTC  CROP  P26 P26_c01.jpg scan_box=1379,1895,1562,2064 size=700x646
2026-12-02 15:51:18 UTC  CROP  P27 P27_c01.jpg scan_box=914,2058,1433,2162 size=700x140
2026-12-02 15:51:18 UTC  CROP  P31 P31_c01.jpg scan_box=1267,2121,1661,2258 size=700x243
2026-12-02 15:51:19 UTC  CROP  P32 P32_c01.jpg scan_box=1144,2226,1674,2347 size=700x160
2026-12-02 15:53:25 UTC  READINGS  places=13 letters=13 seen_sha256=1152c7bb4989e4e89f97d65a72b27969f584a41aa75ea74650ab3f2ebcb51b95
2026-12-02 15:55:45 UTC  CROP  P09 P09_c02.jpg scan_box=1010,610,1105,700 size=700x663
2026-12-02 15:57:22 UTC  CROP  X01 X01_c01.jpg scan_box=837,2144,955,2251 size=700x635 on=G06
2026-12-02 15:59:24 UTC  APPLY  places=13 changed=7 page_sha256=6432237be6771e5073ff5d37be03d86b044f2520e6d93f5415109a368a030308 answers_sha256=26ebb4bd5a5fa211c9a5b4a951720926ad3597e3c37762eb6246b84a3ee08099 unknown_commands=0
2026-12-02 15:59:24 UTC  DONE  all conditions hold
```
