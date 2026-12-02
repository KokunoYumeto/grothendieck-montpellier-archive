# How the run worked: Q133_01_133_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q133_01_133_006

Page: cote 133, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 13:34:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:10:27 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=20
2026-12-02 13:11:46 UTC  CROP  P01 P01_c01.jpg scan_box=956,288,1075,358 size=700x412
2026-12-02 13:11:46 UTC  CROP  P02 P02_c01.jpg scan_box=957,465,1548,581 size=700x137
2026-12-02 13:11:47 UTC  CROP  P04 P04_c01.jpg scan_box=672,637,792,680 size=700x251
2026-12-02 13:11:47 UTC  CROP  P06 P06_c01.jpg scan_box=1262,821,1493,923 size=700x309
2026-12-02 13:11:47 UTC  CROP  P07 P07_c01.jpg scan_box=751,1235,1174,1330 size=700x157
2026-12-02 13:11:47 UTC  CROP  P07 P07_c02.jpg scan_box=1153,1233,1511,1338 size=700x205
2026-12-02 13:11:47 UTC  CROP  P08 P08_c01.jpg scan_box=764,1324,1326,1413 size=700x111
2026-12-02 13:11:47 UTC  CROP  P12 P12_c01.jpg scan_box=676,1735,766,1823 size=700x684
2026-12-02 13:11:47 UTC  CROP  P13 P13_c01.jpg scan_box=561,1807,659,1871 size=700x457
2026-12-02 13:11:48 UTC  CROP  P17 P17_c01.jpg scan_box=562,1958,751,2033 size=700x278
2026-12-02 13:11:48 UTC  CROP  P18 P18_c01.jpg scan_box=1344,1937,1538,2024 size=700x314
2026-12-02 13:12:47 UTC  CROP  P08 P08_c02.jpg scan_box=973,1324,1049,1400 size=700x700
2026-12-02 13:12:47 UTC  CROP  P07 P07_c03.jpg scan_box=519,1235,636,1321 size=700x515
2026-12-02 13:13:23 UTC  READINGS  places=10 letters=19 seen_sha256=333ed8783f6cf831631d6712a2b2fa50fda947a317f17551ad92ffe2a952bb62
2026-12-02 13:16:35 UTC  APPLY  places=10 changed=4 page_sha256=ff7c04092070b3d55f819644468a1c1b421ad9b4a28be2e6700fbdd9279b7fb6 answers_sha256=55f1d6f45f47261e6ec18b64c986e8caacecbaa197bd924a7e90decaebb7e197 unknown_commands=0
2026-12-02 13:16:35 UTC  DONE  all conditions hold
2026-12-02 13:34:34 UTC  DONE  all conditions hold
```
