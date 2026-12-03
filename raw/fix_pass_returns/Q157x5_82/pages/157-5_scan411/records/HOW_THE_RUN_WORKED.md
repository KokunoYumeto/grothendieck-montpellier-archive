# How the run worked: Q157x5_82_157-5_411

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_82_157-5_411

Page: cote 157-5, scan 411. Written by tools/done.py from out/progress.log, 2026-12-03 15:33:26 UTC.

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
| mine | 13 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:28:51 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=21
2026-12-03 15:30:02 UTC  CROP  P01 P01_c01.jpg scan_box=705,44,852,121 size=700x367
2026-12-03 15:30:02 UTC  CROP  P02 P02_c01.jpg scan_box=244,151,436,236 size=700x310
2026-12-03 15:30:03 UTC  CROP  P03 P03_c01.jpg scan_box=578,151,678,218 size=700x469
2026-12-03 15:30:04 UTC  CROP  P04 P04_c01.jpg scan_box=433,247,573,335 size=700x440
2026-12-03 15:30:05 UTC  CROP  P05 P05_c01.jpg scan_box=965,218,1066,307 size=700x617
2026-12-03 15:30:05 UTC  CROP  P06 P06_c01.jpg scan_box=1218,213,1411,319 size=700x384
2026-12-03 15:30:06 UTC  CROP  P08 P08_c01.jpg scan_box=814,539,1166,669 size=700x259
2026-12-03 15:30:07 UTC  CROP  P09 P09_c01.jpg scan_box=1250,743,1388,851 size=700x548
2026-12-03 15:30:07 UTC  CROP  P10 P10_c01.jpg scan_box=1227,1091,1452,1204 size=700x352
2026-12-03 15:30:08 UTC  CROP  P11 P11_c01.jpg scan_box=904,1275,1070,1365 size=700x380
2026-12-03 15:30:08 UTC  CROP  P15 P15_c01.jpg scan_box=436,1765,745,1874 size=700x247
2026-12-03 15:30:09 UTC  CROP  P15 P15_c02.jpg scan_box=849,1703,1293,1836 size=700x210
2026-12-03 15:30:10 UTC  CROP  P16 P16_c01.jpg scan_box=470,2029,564,2100 size=700x529 on=G04
2026-12-03 15:30:10 UTC  CROP  P21 P21_c01.jpg scan_box=1442,2180,1613,2264 size=700x344
2026-12-03 15:31:23 UTC  READINGS  places=13 letters=13 seen_sha256=fc6ec467e5df6722d710d5d97c4013708e9390f836aff1cd2a018f6ad39bd1d3
2026-12-03 15:32:24 UTC  CROP  P01 P01_c02.jpg scan_box=731,1985,879,2062 size=700x364 on=G04
2026-12-03 15:32:25 UTC  CROP  P03 P03_c02.jpg scan_box=989,667,1104,755 size=700x536 on=G02
2026-12-03 15:33:25 UTC  APPLY  places=13 changed=13 page_sha256=c7f6f700a4b94a4db6673c818c9d472dc72054382f60338318a96a23b2a923f5 answers_sha256=3577787fef2d15c9f888533cba60a8f7d7201c212ccfb73e2d472d5e5a08c553 unknown_commands=0
2026-12-03 15:33:26 UTC  DONE  all conditions hold
```
