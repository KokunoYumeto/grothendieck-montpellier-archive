# How the run worked: Q80_01_80_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_01_80_005

Page: cote 80, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 13:28:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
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
| INK | 2 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:08:55 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=17
2026-12-02 13:09:51 UTC  CROP  P01 P01_c01.jpg scan_box=569,77,781,152 size=700x248
2026-12-02 13:09:51 UTC  CROP  P01 P01_c02.jpg scan_box=191,140,305,234 size=700x577
2026-12-02 13:09:51 UTC  CROP  P02 P02_c01.jpg scan_box=229,246,428,339 size=700x327
2026-12-02 13:09:51 UTC  CROP  P05 P05_c01.jpg scan_box=632,442,829,505 size=700x224
2026-12-02 13:09:52 UTC  CROP  P07 P07_c01.jpg scan_box=230,637,484,744 size=700x295
2026-12-02 13:09:52 UTC  CROP  P07 P07_c02.jpg scan_box=1329,541,1486,605 size=700x285
2026-12-02 13:09:52 UTC  CROP  P12 P12_c01.jpg scan_box=221,1034,462,1154 size=700x349
2026-12-02 13:09:52 UTC  CROP  P14 P14_c01.jpg scan_box=519,1269,714,1339 size=700x251
2026-12-02 13:09:52 UTC  CROP  P16 P16_c01.jpg scan_box=516,1449,952,1688 size=700x384
2026-12-02 13:09:52 UTC  CROP  P17 P17_c01.jpg scan_box=1022,1793,1343,1882 size=700x194
2026-12-02 13:11:05 UTC  READINGS  places=8 letters=15 seen_sha256=22ea37d5837e105191d2e3b08d0cd731d75e90e80d3fb8dcaf5eed1cc2ea5a38
2026-12-02 13:12:15 UTC  CROP  X01 X01_c01.jpg scan_box=1352,547,1478,605 size=700x322 on=G02
2026-12-02 13:12:16 UTC  CROP  P08 P08_c01.jpg scan_box=843,720,992,836 size=700x545
2026-12-02 13:13:15 UTC  APPLY  places=8 changed=4 page_sha256=ad572e2d41a5cb58021907238fcb317d33f7383f54f1a20c658eaf59a36143fe answers_sha256=afd23066c381200597912af9290c0dbe66ef0f9334e0938323ac4a8abd64f947 unknown_commands=0
2026-12-02 13:13:15 UTC  DONE  all conditions hold
2026-12-02 13:28:43 UTC  DONE  all conditions hold
```
