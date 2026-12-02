# How the run worked: Q19_09_19_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_09_19_053

Page: cote 19, scan 53. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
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
| INK | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:01:43 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=11
2026-12-02 12:02:41 UTC  CROP  P02 P02_c01.jpg scan_box=356,305,587,440 size=700x409
2026-12-02 12:02:41 UTC  CROP  P03 P03_c01.jpg scan_box=400,426,529,509 size=700x450
2026-12-02 12:02:41 UTC  CROP  P04 P04_c01.jpg scan_box=913,415,1032,501 size=700x506
2026-12-02 12:02:41 UTC  CROP  P06 P06_c01.jpg scan_box=537,730,880,845 size=700x235
2026-12-02 12:02:41 UTC  CROP  P06 P06_c02.jpg scan_box=892,725,1247,832 size=700x211
2026-12-02 12:02:42 UTC  CROP  P07 P07_c01.jpg scan_box=478,859,660,935 size=700x292
2026-12-02 12:02:42 UTC  CROP  P08 P08_c01.jpg scan_box=1242,822,1335,891 size=700x519
2026-12-02 12:02:42 UTC  CROP  P09 P09_c01.jpg scan_box=383,953,605,1024 size=700x224
2026-12-02 12:02:42 UTC  CROP  P10 P10_c01.jpg scan_box=595,1012,961,1111 size=700x189
2026-12-02 12:02:43 UTC  CROP  P10 P10_c02.jpg scan_box=959,1010,1229,1107 size=700x251
2026-12-02 12:02:43 UTC  CROP  P12 P12_c01.jpg scan_box=619,1680,746,1750 size=700x386
2026-12-02 12:02:43 UTC  CROP  P13 P13_c01.jpg scan_box=431,1745,732,1851 size=700x247
2026-12-02 12:02:43 UTC  CROP  P13 P13_c02.jpg scan_box=721,1737,1046,1814 size=700x166
2026-12-02 12:02:44 UTC  CROP  P14 P14_c01.jpg scan_box=1024,41,1638,133 size=700x105 on=page.jpg
2026-12-02 12:02:44 UTC  CROP  X01 X01_c01.jpg scan_box=377,1909,857,2046 size=700x200 on=page.jpg
2026-12-02 12:03:59 UTC  READINGS  places=10 letters=18 seen_sha256=62eb88fb2724d7d036b3932d1106f1376256ecb1e3f771629700a98905fe6213
2026-12-02 12:06:56 UTC  APPLY  places=10 changed=6 page_sha256=2997f9752fe935060cd7f87104482fc40d4b7b3a7895c481df41310eb9fc464d answers_sha256=25c1ad19e9d0a8f1e6d3e831067f1a0fd382f41fa59f07fe24083999e6836a7b unknown_commands=0
2026-12-02 12:06:56 UTC  DONE  all conditions hold
2026-12-02 12:10:27 UTC  DONE  all conditions hold
```
