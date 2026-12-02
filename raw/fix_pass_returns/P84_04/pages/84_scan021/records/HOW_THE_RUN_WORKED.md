# How the run worked: P84_04_84_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_04_84_021

Page: cote 84, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 08:20:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:41:52 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=19
2026-12-01 18:42:17 UTC  CROP  P03 P03_c01.jpg scan_box=593,143,661,209 size=700x679
2026-12-01 18:42:17 UTC  CROP  P04 P04_c01.jpg scan_box=506,194,688,311 size=700x450
2026-12-01 18:42:18 UTC  CROP  P04 P04_c02.jpg scan_box=836,193,1035,293 size=700x352
2026-12-01 18:42:18 UTC  CROP  P06 P06_c01.jpg scan_box=403,439,512,530 size=700x584
2026-12-01 18:42:19 UTC  CROP  P09 P09_c01.jpg scan_box=560,681,1004,838 size=700x248
2026-12-01 18:42:19 UTC  CROP  P13 P13_c01.jpg scan_box=1429,1299,1547,1421 size=677x700
2026-12-01 18:42:20 UTC  CROP  P14 P14_c01.jpg scan_box=633,1707,988,1817 size=700x217
2026-12-01 18:42:20 UTC  CROP  P14 P14_c02.jpg scan_box=1076,1703,1352,1810 size=700x271
2026-12-01 18:42:21 UTC  CROP  P14 P14_c03.jpg scan_box=723,1826,1257,1934 size=700x142
2026-12-01 18:42:21 UTC  CROP  P15 P15_c01.jpg scan_box=230,2005,459,2077 size=700x220
2026-12-01 18:42:22 UTC  CROP  P16 P16_c01.jpg scan_box=554,2045,1109,2144 size=700x125
2026-12-01 18:42:22 UTC  CROP  P19 P19_c01.jpg scan_box=567,2231,722,2309 size=700x352
2026-12-01 18:43:05 UTC  READINGS  places=10 letters=20 seen_sha256=f2a864001bad77dc681be53942e60d06fb4457fd1669d580a8ef36bf8473ea25
2026-12-02 07:59:27 UTC  APPLY  places=10 changed=5 page_sha256=7e6c635a231f9584b285b367be7f189966b37c1cb73f9326bda2917605e1b98d answers_sha256=bb96d8f884f90b38edae52d7771f62e381a9554093a4c5c29fd188451fedaab2 unknown_commands=0
2026-12-02 07:59:27 UTC  DONE  all conditions hold
2026-12-02 08:20:07 UTC  DONE  all conditions hold
```
