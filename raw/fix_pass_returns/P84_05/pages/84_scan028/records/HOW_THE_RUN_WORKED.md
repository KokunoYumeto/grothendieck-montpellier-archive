# How the run worked: P84_05_84_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_05_84_028

Page: cote 84, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 08:34:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 5 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 6 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 7 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:15:54 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=18
2026-12-02 08:17:24 UTC  CROP  P01 P01_c01.jpg scan_box=458,81,587,142 size=700x331
2026-12-02 08:17:24 UTC  CROP  P04 P04_c01.jpg scan_box=481,233,944,300 size=700x101
2026-12-02 08:17:24 UTC  CROP  P04 P04_c02.jpg scan_box=684,279,806,363 size=700x482
2026-12-02 08:17:24 UTC  CROP  P05 P05_c01.jpg scan_box=967,201,1324,286 size=700x167
2026-12-02 08:17:24 UTC  CROP  P06 P06_c01.jpg scan_box=1264,250,1442,325 size=700x295
2026-12-02 08:17:24 UTC  CROP  P07 P07_c01.jpg scan_box=243,427,378,492 size=700x337
2026-12-02 08:17:25 UTC  CROP  P10 P10_c01.jpg scan_box=576,1309,750,1403 size=700x378
2026-12-02 08:17:25 UTC  CROP  P11 P11_c01.jpg scan_box=1285,1313,1488,1399 size=700x297
2026-12-02 08:17:25 UTC  CROP  P12 P12_c01.jpg scan_box=576,1518,798,1610 size=700x290
2026-12-02 08:17:25 UTC  CROP  P14 P14_c01.jpg scan_box=771,1725,915,1803 size=700x379
2026-12-02 08:17:25 UTC  CROP  P14 P14_c02.jpg scan_box=624,1827,696,1893 size=700x642
2026-12-02 08:17:25 UTC  CROP  P16 P16_c01.jpg scan_box=212,2043,861,2164 size=700x131
2026-12-02 08:17:26 UTC  CROP  P17 P17_c01.jpg scan_box=1453,1959,1665,2077 size=700x390
2026-12-02 08:17:26 UTC  CROP  P18 P18_c01.jpg scan_box=598,2168,861,2249 size=700x216
2026-12-02 08:17:26 UTC  CROP  P18 P18_c02.jpg scan_box=871,2100,958,2206 size=575x700
2026-12-02 08:17:26 UTC  CROP  P18 P18_c03.jpg scan_box=984,2127,1186,2217 size=700x312
2026-12-02 08:19:35 UTC  READINGS  places=16 letters=30 seen_sha256=2d2479c9110bb853ae5399a8c4bdccee9db1b873fea72b3a16a7e861718afa60
2026-12-02 08:20:53 UTC  CROP  P05 P05_c02.jpg scan_box=967,209,1050,279 size=700x590
2026-12-02 08:20:53 UTC  CROP  P07 P07_c02.jpg scan_box=381,908,532,974 size=700x306 on=G02
2026-12-02 08:20:53 UTC  CROP  P18 P18_c04.jpg scan_box=175,2203,842,2347 size=700x151 on=page.jpg
2026-12-02 08:22:05 UTC  APPLY  places=16 changed=5 page_sha256=a85473c14d40373cec5348b54f56298c7d875bb33fd3d60c235bde8bf418fb34 answers_sha256=e276e4b27e8647cf7aa541683f613c62734d1185b6d5495f308c695add5abc5a unknown_commands=0
2026-12-02 08:22:05 UTC  DONE  all conditions hold
2026-12-02 08:34:03 UTC  APPLY  places=16 changed=5 page_sha256=a85473c14d40373cec5348b54f56298c7d875bb33fd3d60c235bde8bf418fb34 answers_sha256=e8b550cbc88c274ded8ba1930fc652195a40d0d5e028867071ee39a0aba1181e unknown_commands=0
2026-12-02 08:34:03 UTC  DONE  all conditions hold
```
