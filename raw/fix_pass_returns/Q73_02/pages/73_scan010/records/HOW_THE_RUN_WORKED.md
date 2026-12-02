# How the run worked: Q73_02_73_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q73_02_73_010

Page: cote 73, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 13:27:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:50:58 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=15
2026-12-02 12:52:58 UTC  CROP  P01 P01_c01.jpg scan_box=186,20,482,163 size=700x338
2026-12-02 12:52:58 UTC  CROP  P01 P01_c02.jpg scan_box=632,28,933,140 size=700x260
2026-12-02 12:52:58 UTC  CROP  P04 P04_c01.jpg scan_box=276,432,727,567 size=700x210
2026-12-02 12:52:59 UTC  CROP  P05 P05_c01.jpg scan_box=977,464,1169,551 size=700x317
2026-12-02 12:53:00 UTC  CROP  P06 P06_c01.jpg scan_box=561,666,823,744 size=700x208
2026-12-02 12:53:00 UTC  CROP  P06 P06_c02.jpg scan_box=644,735,1028,829 size=700x171
2026-12-02 12:53:00 UTC  CROP  P07 P07_c01.jpg scan_box=1176,926,1607,1041 size=700x187
2026-12-02 12:53:01 UTC  CROP  P07 P07_c02.jpg scan_box=279,856,829,1052 size=700x249
2026-12-02 12:53:01 UTC  CROP  P09 P09_c01.jpg scan_box=387,1269,946,1542 size=700x342
2026-12-02 12:53:01 UTC  CROP  P11 P11_c01.jpg scan_box=1016,1719,1638,1856 size=700x154
2026-12-02 12:53:02 UTC  CROP  P11 P11_c02.jpg scan_box=605,1770,1008,1877 size=700x186
2026-12-02 12:53:02 UTC  CROP  P12 P12_c01.jpg scan_box=639,1871,995,1956 size=700x167
2026-12-02 12:53:03 UTC  CROP  P14 P14_c01.jpg scan_box=1281,1863,1413,1938 size=700x398
2026-12-02 12:53:03 UTC  CROP  P15 P15_c01.jpg scan_box=259,2023,502,2340 size=537x700
2026-12-02 12:53:03 UTC  CROP  P15 P15_c02.jpg scan_box=518,2256,934,2356 size=700x168
2026-12-02 12:54:31 UTC  READINGS  places=10 letters=18 seen_sha256=901f6c0346dfeb8c850c01269ff736c972b934742ec2dc496493bdef5deea6ca
2026-12-02 12:56:17 UTC  CROP  P09 P09_c02.jpg scan_box=1069,1324,1218,1425 size=700x474
2026-12-02 12:58:24 UTC  APPLY  places=10 changed=9 page_sha256=c872c79ad4547042d1989d20c7481fc4024f947284d6245a5358a21bbfe854a0 answers_sha256=f740cdd81cbd3e06a233594257ba0590b7edd763f30ba770e68e20c300be2792 unknown_commands=0
2026-12-02 12:58:24 UTC  DONE  all conditions hold
2026-12-02 13:23:51 UTC  READINGS  places=10 letters=18 seen_sha256=4f65da18a837115d66c03da806f707fb6b1d54e79311a6e823a54de7904cc665
2026-12-02 13:23:51 UTC  APPLY  places=10 changed=9 page_sha256=c872c79ad4547042d1989d20c7481fc4024f947284d6245a5358a21bbfe854a0 answers_sha256=d1e26007e65649e2948ad84c8a99730c3dd07fd0bae0a600961f1ad714bbc1da unknown_commands=0
2026-12-02 13:23:52 UTC  DONE  all conditions hold
2026-12-02 13:27:10 UTC  DONE  all conditions hold
```
