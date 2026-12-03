# How the run worked: Q157x2_55_157-2_277

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_55_157-2_277

Page: cote 157-2, scan 277. Written by tools/done.py from out/progress.log, 2026-12-03 18:39:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:26:26 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=11
2026-12-03 18:28:03 UTC  CROP  P01 P01_c01.jpg scan_box=211,685,351,821 size=700x680 on=page.jpg
2026-12-03 18:28:03 UTC  CROP  P03 P03_c01.jpg scan_box=740,660,850,742 size=700x522
2026-12-03 18:28:03 UTC  CROP  P04 P04_c01.jpg scan_box=990,824,1182,927 size=700x376
2026-12-03 18:28:03 UTC  CROP  P04 P04_c02.jpg scan_box=1298,875,1510,1116 size=616x700
2026-12-03 18:28:04 UTC  CROP  P05 P05_c01.jpg scan_box=1096,1658,1356,1733 size=700x202
2026-12-03 18:28:04 UTC  CROP  P08 P08_c01.jpg scan_box=769,2103,975,2164 size=700x207 on=G03
2026-12-03 18:28:04 UTC  CROP  P12 P12_c01.jpg scan_box=526,669,958,1108 size=689x700 on=page.jpg
2026-12-03 18:28:04 UTC  CROP  P12 P12_c02.jpg scan_box=23,1482,455,1929 size=677x700 on=page.jpg
2026-12-03 18:30:39 UTC  CROP  P12 P12_c03.jpg scan_box=379,1028,842,1503 size=682x700 on=page.jpg
2026-12-03 18:31:13 UTC  READINGS  places=6 letters=6 seen_sha256=b2d196210f518d215992214c24e293d261f7c073b93592fbbc129f8b627b248d
2026-12-03 18:34:30 UTC  CROP  X01 X01_c01.jpg scan_box=642,167,966,267 size=700x216 on=page.jpg
2026-12-03 18:34:30 UTC  CROP  X02 X02_c01.jpg scan_box=1340,446,1672,546 size=700x211 on=page.jpg
2026-12-03 18:39:18 UTC  APPLY  places=6 changed=5 page_sha256=e0f47d7fb7e4c0fe9aa37e18a6d8dc1865edd5b25e3f8d4ab041651a55ede15f answers_sha256=b023f34053afcfae433f057a7aa22145ff23fa14f028bc82acf871894daef84a unknown_commands=0
2026-12-03 18:39:18 UTC  DONE  all conditions hold
2026-12-03 18:39:45 UTC  DONE  all conditions hold
```
