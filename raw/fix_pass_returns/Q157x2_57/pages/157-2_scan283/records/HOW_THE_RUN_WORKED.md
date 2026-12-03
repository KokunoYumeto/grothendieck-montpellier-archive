# How the run worked: Q157x2_57_157-2_283

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_57_157-2_283

Page: cote 157-2, scan 283. Written by tools/done.py from out/progress.log, 2026-12-03 20:46:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:39:33 UTC  PLACES  places=8 pictures=6 his=0 placed_by_map=14
2026-12-03 20:39:53 UTC  CROP  P02 P02_c01.jpg scan_box=342,643,484,728 size=700x419
2026-12-03 20:39:54 UTC  CROP  P03 P03_c01.jpg scan_box=1003,794,1254,863 size=700x192
2026-12-03 20:39:54 UTC  CROP  P07 P07_c01.jpg scan_box=475,1350,621,1419 size=700x331
2026-12-03 20:39:54 UTC  CROP  P08 P08_c01.jpg scan_box=833,1594,1038,1684 size=700x307
2026-12-03 20:39:54 UTC  CROP  P11 P11_c01.jpg scan_box=407,2012,555,2105 size=700x440
2026-12-03 20:39:54 UTC  CROP  P12 P12_c01.jpg scan_box=732,1996,917,2095 size=700x375
2026-12-03 20:39:54 UTC  CROP  P13 P13_c01.jpg scan_box=1421,1964,1634,2046 size=700x269
2026-12-03 20:39:54 UTC  CROP  P14 P14_c01.jpg scan_box=674,2057,1115,2162 size=700x167
2026-12-03 20:39:54 UTC  CROP  P14 P14_c02.jpg scan_box=1239,2036,1490,2124 size=700x245
2026-12-03 20:39:54 UTC  CROP  P14 P14_c03.jpg scan_box=281,2166,819,2281 size=700x150
2026-12-03 20:40:10 UTC  READINGS  places=8 letters=8 seen_sha256=54fc494358c948ebfdea304d4249b4c756cc8cb44e2eb5e24e9c3814ad4eb570
2026-12-03 20:40:17 UTC  CROP  X01 X01_c01.jpg scan_box=756,1811,889,1885 size=700x389 on=G05
2026-12-03 20:40:45 UTC  APPLY  places=8 changed=5 page_sha256=b27834ba22ee6ca6837cb865e9fd8109db98a11758f4aad9b201b2094af2abb4 answers_sha256=59b8e85c2cda46fb6bfd6ce21f5c4970dd7966fa6881430b9a765eaa20cf1fbf unknown_commands=0
2026-12-03 20:40:46 UTC  DONE  all conditions hold
2026-12-03 20:46:38 UTC  DONE  all conditions hold
```
