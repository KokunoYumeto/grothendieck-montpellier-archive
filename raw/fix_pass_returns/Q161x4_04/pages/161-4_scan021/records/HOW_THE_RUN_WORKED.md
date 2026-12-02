# How the run worked: Q161x4_04_161-4_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x4_04_161-4_021

Page: cote 161-4, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:30:59 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=12
2026-12-02 08:31:59 UTC  CROP  P01 P01_c01.jpg scan_box=448,164,635,263 size=700x371
2026-12-02 08:31:59 UTC  CROP  P01 P01_c02.jpg scan_box=779,150,880,231 size=700x561
2026-12-02 08:31:59 UTC  CROP  P02 P02_c01.jpg scan_box=368,363,582,579 size=694x700
2026-12-02 08:31:59 UTC  CROP  P03 P03_c01.jpg scan_box=814,456,1011,645 size=700x672
2026-12-02 08:31:59 UTC  CROP  P05 P05_c01.jpg scan_box=851,729,963,784 size=700x344
2026-12-02 08:31:59 UTC  CROP  P06 P06_c01.jpg scan_box=1320,718,1536,787 size=700x224
2026-12-02 08:31:59 UTC  CROP  P07 P07_c01.jpg scan_box=936,787,1220,850 size=700x155
2026-12-02 08:32:00 UTC  CROP  P08 P08_c01.jpg scan_box=1473,791,1688,865 size=700x241
2026-12-02 08:32:00 UTC  CROP  P11 P11_c01.jpg scan_box=439,1197,618,1330 size=700x520
2026-12-02 08:32:00 UTC  CROP  P12 P12_c01.jpg scan_box=1096,1169,1257,1270 size=700x439
2026-12-02 08:32:00 UTC  CROP  X01 X01_c01.jpg scan_box=637,647,801,745 size=700x418 on=G02
2026-12-02 08:32:00 UTC  CROP  X02 X02_c01.jpg scan_box=1235,790,1354,844 size=700x318 on=G02
2026-12-02 08:32:00 UTC  CROP  X03 X03_c01.jpg scan_box=824,1299,1681,1409 size=700x90 on=page.jpg
2026-12-02 08:32:55 UTC  READINGS  places=9 letters=18 seen_sha256=6b47fc7874dcff23066d82829f6227f98df45769bd198256a835759fbd12a04a
2026-12-02 08:34:07 UTC  CROP  P01 P01_c03.jpg scan_box=1314,163,1671,291 size=700x251
2026-12-02 08:35:20 UTC  APPLY  places=9 changed=6 page_sha256=1e90a30db073c18575cdcd6f47a5d7d9c4b05daef62f254bd53ae3cae8d5c924 answers_sha256=b39a19f37232256b80e6206dfe26d98af06c48d92350d1e8c0aaddff958c1d1c unknown_commands=0
2026-12-02 08:35:20 UTC  DONE  all conditions hold
2026-12-02 09:01:40 UTC  DONE  all conditions hold
```
