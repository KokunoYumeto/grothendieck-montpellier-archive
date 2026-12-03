# How the run worked: Q157x2_48_157-2_238

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_48_157-2_238

Page: cote 157-2, scan 238. Written by tools/done.py from out/progress.log, 2026-12-03 15:53:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:47:09 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=26
2026-12-03 15:48:29 UTC  CROP  P01 P01_c01.jpg scan_box=713,61,1081,122 size=700x116
2026-12-03 15:48:29 UTC  CROP  P02 P02_c01.jpg scan_box=1349,64,1658,147 size=700x188
2026-12-03 15:48:29 UTC  CROP  P05 P05_c01.jpg scan_box=271,229,428,320 size=700x406
2026-12-03 15:48:30 UTC  CROP  P09 P09_c01.jpg scan_box=1271,345,1657,431 size=700x156
2026-12-03 15:48:30 UTC  CROP  P11 P11_c01.jpg scan_box=1210,743,1469,802 size=700x159
2026-12-03 15:48:30 UTC  CROP  P12 P12_c01.jpg scan_box=1178,783,1355,857 size=700x293
2026-12-03 15:48:30 UTC  CROP  P13 P13_c01.jpg scan_box=1352,799,1666,891 size=700x205
2026-12-03 15:48:31 UTC  CROP  P14 P14_c01.jpg scan_box=539,911,646,996 size=700x556
2026-12-03 15:48:31 UTC  CROP  P17 P17_c01.jpg scan_box=264,1170,533,1249 size=700x206
2026-12-03 15:48:31 UTC  CROP  P20 P20_c01.jpg scan_box=274,1381,471,1480 size=700x352
2026-12-03 15:48:31 UTC  CROP  P23 P23_c01.jpg scan_box=1283,1419,1508,1522 size=700x320
2026-12-03 15:48:32 UTC  CROP  P26 P26_c01.jpg scan_box=687,2158,1125,2256 size=700x157
2026-12-03 15:49:17 UTC  CROP  P26 P26_c02.jpg scan_box=788,2228,1028,2325 size=700x283
2026-12-03 15:50:39 UTC  READINGS  places=12 letters=12 seen_sha256=aaf1061bf4383e0a1e508d583fcc68e4063d9bcc7c117d9509a0752ee04a6db8
2026-12-03 15:52:12 UTC  CROP  P09 P09_c02.jpg scan_box=1537,356,1613,428 size=700x663
2026-12-03 15:53:27 UTC  APPLY  places=12 changed=10 page_sha256=51285373ec019da69984b50dea52dd752c654b3109d0d3339122bff82447f416 answers_sha256=a24416b57eb7b39b41bfb3593f0a16aeca92915867bfe1d58fb96ccc940fd7f0 unknown_commands=0
2026-12-03 15:53:27 UTC  DONE  all conditions hold
```
