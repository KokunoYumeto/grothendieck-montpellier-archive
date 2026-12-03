# How the run worked: Q157x3_29_157-3_144

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_29_157-3_144

Page: cote 157-3, scan 144. Written by tools/done.py from out/progress.log, 2026-12-03 20:14:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:10:54 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=18
2026-12-03 20:11:03 UTC  CROP  P09 P09_c01.jpg scan_box=1362,639,1639,775 size=700x344
2026-12-03 20:11:03 UTC  CROP  P12 P12_c01.jpg scan_box=386,1022,739,1176 size=700x305
2026-12-03 20:11:03 UTC  CROP  P12 P12_c02.jpg scan_box=732,1018,976,1224 size=700x591
2026-12-03 20:11:03 UTC  CROP  P12 P12_c03.jpg scan_box=1034,1015,1337,1129 size=700x263
2026-12-03 20:11:03 UTC  CROP  P14 P14_c01.jpg scan_box=1401,1158,1663,1253 size=700x254
2026-12-03 20:11:03 UTC  CROP  P17 P17_c01.jpg scan_box=1281,1621,1640,1738 size=700x228
2026-12-03 20:11:03 UTC  CROP  P19 P19_c01.jpg scan_box=1271,1950,1644,2067 size=700x220 on=G03
2026-12-03 20:11:03 UTC  CROP  X01 X01_c01.jpg scan_box=1091,1366,1500,1512 size=700x250 on=G03
2026-12-03 20:11:15 UTC  READINGS  places=5 letters=5 seen_sha256=2cbd1fddddbec11d30e76914f987d7fbc1455546f0a51df35738aeddcb5ea71b
2026-12-03 20:11:40 UTC  APPLY  places=5 changed=4 page_sha256=64b65977c3cdf184578d47163fcb6b34d919bfec8f693df8c87dbc0dfa89012f answers_sha256=2bb8a4f852cd568ff3d886c1e17f92280b0416918dc912ed7ccd75ef1ff9c53a unknown_commands=0
2026-12-03 20:11:40 UTC  DONE  all conditions hold
2026-12-03 20:14:28 UTC  DONE  all conditions hold
```
