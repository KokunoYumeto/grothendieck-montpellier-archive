# How the run worked: Q157x3_57_157-3_285

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_57_157-3_285

Page: cote 157-3, scan 285. Written by tools/done.py from out/progress.log, 2026-12-03 20:45:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:42:47 UTC  PLACES  places=4 pictures=4 his=0 placed_by_map=20
2026-12-03 20:42:53 UTC  CROP  P01 P01_c01.jpg scan_box=317,97,446,202 size=700x570
2026-12-03 20:42:53 UTC  CROP  P10 P10_c01.jpg scan_box=784,678,951,789 size=700x465
2026-12-03 20:42:53 UTC  CROP  P11 P11_c01.jpg scan_box=681,777,1086,905 size=700x221
2026-12-03 20:42:54 UTC  CROP  P12 P12_c01.jpg scan_box=607,912,761,1017 size=700x477
2026-12-03 20:42:54 UTC  CROP  P18 P18_c01.jpg scan_box=1310,1726,1628,1837 size=700x244
2026-12-03 20:42:54 UTC  CROP  P15 P15_c01.jpg scan_box=1342,1542,1518,1635 size=700x370
2026-12-03 20:43:03 UTC  READINGS  places=4 letters=4 seen_sha256=10f1cf6dee5bffcac57da62aec581b43637ee7df54dbada7406323651275e038
2026-12-03 20:43:20 UTC  APPLY  places=4 changed=4 page_sha256=200df0773630f0e2617430d600b8db8bd00fcc658ede6e3fc4a8841a10e6ec85 answers_sha256=89e59d18cfb4cc9bf1246d8dc9df5a1f475d6e22280240382764ad013ddc1f44 unknown_commands=0
2026-12-03 20:43:20 UTC  DONE  all conditions hold
2026-12-03 20:45:03 UTC  DONE  all conditions hold
```
