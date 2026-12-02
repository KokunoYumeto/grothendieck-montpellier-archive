# How the run worked: Q40_05_40_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q40_05_40_022

Page: cote 40, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 11:59:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:26:53 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=24
2026-12-02 11:28:50 UTC  CROP  P01 P01_c01.jpg scan_box=309,499,634,569 size=700x151
2026-12-02 11:28:50 UTC  CROP  P01 P01_c02.jpg scan_box=1212,147,1485,249 size=700x262
2026-12-02 11:28:51 UTC  CROP  P03 P03_c01.jpg scan_box=1061,589,1396,672 size=700x173
2026-12-02 11:28:51 UTC  CROP  P04 P04_c01.jpg scan_box=316,699,838,753 size=700x72
2026-12-02 11:28:51 UTC  CROP  P08 P08_c01.jpg scan_box=1281,711,1502,782 size=700x225
2026-12-02 11:28:51 UTC  CROP  P10 P10_c01.jpg scan_box=1070,917,1253,984 size=700x256
2026-12-02 11:28:51 UTC  CROP  P11 P11_c01.jpg scan_box=598,1031,680,1108 size=700x657
2026-12-02 11:28:51 UTC  CROP  P12 P12_c01.jpg scan_box=713,1014,916,1094 size=700x276
2026-12-02 11:28:52 UTC  CROP  P13 P13_c01.jpg scan_box=1329,1024,1545,1093 size=700x224
2026-12-02 11:28:52 UTC  CROP  P14 P14_c01.jpg scan_box=350,1116,442,1177 size=700x464
2026-12-02 11:28:52 UTC  CROP  P15 P15_c01.jpg scan_box=1040,1171,1596,1261 size=700x113
2026-12-02 11:28:52 UTC  CROP  P17 P17_c01.jpg scan_box=1481,1385,1640,1451 size=700x291
2026-12-02 11:28:52 UTC  CROP  P18 P18_c01.jpg scan_box=479,1562,559,1615 size=700x464
2026-12-02 11:28:52 UTC  CROP  P19 P19_c01.jpg scan_box=1195,1537,1398,1609 size=700x248
2026-12-02 11:28:53 UTC  CROP  P20 P20_c01.jpg scan_box=482,1633,1030,1688 size=700x70
2026-12-02 11:28:53 UTC  CROP  P21 P21_c01.jpg scan_box=1627,1669,1696,1735 size=700x670
2026-12-02 11:28:53 UTC  CROP  P22 P22_c01.jpg scan_box=605,1772,777,1844 size=700x293
2026-12-02 11:28:53 UTC  CROP  P23 P23_c01.jpg scan_box=784,1762,915,1876 size=700x609
2026-12-02 11:28:53 UTC  CROP  P23 P23_c02.jpg scan_box=1035,1747,1174,1866 size=700x599
2026-12-02 11:28:54 UTC  CROP  P24 P24_c01.jpg scan_box=912,1867,1443,1929 size=700x82
2026-12-02 11:30:24 UTC  READINGS  places=18 letters=35 seen_sha256=2a1632732d3e0966bb84800c8c6a0860e180dbdbf21fed26e9ff86eceb004b1f
2026-12-02 11:31:50 UTC  CROP  X01 X01_c01.jpg scan_box=517,1839,677,1890 size=700x223 on=G04
2026-12-02 11:33:55 UTC  APPLY  places=18 changed=10 page_sha256=03c1c28893f0d2f52a48cf22b82459643f486e1062ec8c81dfd6bffe5872430f answers_sha256=e26f098f6f1a9ee93745cd263795f92616cb01f9e69b9dc53941ad9c8009c8ec unknown_commands=0
2026-12-02 11:33:55 UTC  DONE  all conditions hold
2026-12-02 11:59:58 UTC  DONE  all conditions hold
```
