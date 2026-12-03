# How the run worked: Q157x5_40_157-5_204

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_40_157-5_204

Page: cote 157-5, scan 204. Written by tools/done.py from out/progress.log, 2026-12-03 16:16:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:07:44 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=18
2026-12-03 16:08:41 UTC  CROP  P02 P02_c01.jpg scan_box=531,155,906,284 size=700x241 on=page.jpg
2026-12-03 16:08:41 UTC  CROP  P03 P03_c01.jpg scan_box=543,396,662,495 size=700x582
2026-12-03 16:08:41 UTC  CROP  P05 P05_c01.jpg scan_box=977,715,1218,802 size=700x253
2026-12-03 16:08:42 UTC  CROP  P05 P05_c02.jpg scan_box=561,770,869,871 size=700x230
2026-12-03 16:08:42 UTC  CROP  P08 P08_c01.jpg scan_box=679,1354,811,1450 size=700x509
2026-12-03 16:08:42 UTC  CROP  P09 P09_c01.jpg scan_box=860,1352,1038,1448 size=700x378
2026-12-03 16:08:42 UTC  CROP  P10 P10_c01.jpg scan_box=370,1557,591,1628 size=700x225
2026-12-03 16:08:43 UTC  CROP  P11 P11_c01.jpg scan_box=538,1587,919,1725 size=700x254
2026-12-03 16:08:43 UTC  CROP  P11 P11_c02.jpg scan_box=1017,1546,1640,1687 size=700x158
2026-12-03 16:08:43 UTC  CROP  P12 P12_c01.jpg scan_box=648,1701,1026,1807 size=700x196
2026-12-03 16:08:43 UTC  CROP  P13 P13_c01.jpg scan_box=1088,1692,1470,1771 size=700x145
2026-12-03 16:08:44 UTC  CROP  P16 P16_c01.jpg scan_box=296,2048,534,2179 size=700x385
2026-12-03 16:08:44 UTC  CROP  P18 P18_c01.jpg scan_box=1013,2017,1150,2113 size=700x491
2026-12-03 16:10:15 UTC  CROP  P11 P11_c03.jpg scan_box=1495,1538,1593,1615 size=700x550
2026-12-03 16:11:01 UTC  READINGS  places=11 letters=11 seen_sha256=731c37f29956ec7b2a5c550490bbc080efc19f794e43aae446f3534521345861
2026-12-03 16:15:41 UTC  APPLY  places=11 changed=10 page_sha256=86f4f3b1a1ad2e7cb54a342e7524657188154364b9b8019acf63109499aece02 answers_sha256=55b09b09b801f4653b6717fe002b1c024e8e36b6cf7e2f98ac55b629aca62560 unknown_commands=0
2026-12-03 16:15:41 UTC  DONE  all conditions hold
2026-12-03 16:16:18 UTC  DONE  all conditions hold
```
