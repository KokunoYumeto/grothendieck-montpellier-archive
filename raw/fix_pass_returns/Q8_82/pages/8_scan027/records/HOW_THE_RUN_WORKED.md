# How the run worked: Q8_82_8_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q8_82_8_027

Page: cote 8, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 09:51:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:14:38 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=13
2026-12-02 09:15:46 UTC  CROP  P04 P04_c01.jpg scan_box=668,426,999,536 size=700x233
2026-12-02 09:15:46 UTC  CROP  P06 P06_c01.jpg scan_box=896,526,1071,601 size=700x300
2026-12-02 09:15:46 UTC  CROP  P07 P07_c01.jpg scan_box=622,601,746,711 size=700x621
2026-12-02 09:15:47 UTC  CROP  P08 P08_c01.jpg scan_box=846,717,1017,798 size=700x332
2026-12-02 09:15:47 UTC  CROP  P09 P09_c01.jpg scan_box=1147,688,1391,759 size=700x204
2026-12-02 09:15:47 UTC  CROP  P12 P12_c01.jpg scan_box=867,803,1049,887 size=700x323
2026-12-02 09:15:47 UTC  CROP  P13 P13_c01.jpg scan_box=638,1068,723,1169 size=589x700
2026-12-02 09:15:47 UTC  CROP  P13 P13_c02.jpg scan_box=1446,1181,1632,1276 size=700x358
2026-12-02 09:15:47 UTC  CROP  P15 P15_c01.jpg scan_box=1137,1181,1650,1331 size=700x205 on=G03
2026-12-02 09:16:19 UTC  READINGS  places=8 letters=14 seen_sha256=6359a1e8ab8b8f152e3c4cd7f36067c8f4768dbcbceb9ef53956a34736c79e91
2026-12-02 09:16:46 UTC  CROP  P15 P15_c02.jpg scan_box=1212,980,1373,1046 size=700x287 on=G03
2026-12-02 09:16:46 UTC  CROP  P03 P03_c01.jpg scan_box=903,326,1114,417 size=700x302
2026-12-02 09:17:46 UTC  APPLY  places=8 changed=4 page_sha256=abd605363a99e917b9ee2434b479e24a1d6c03f34dc1e34bf3f4c4d3aad3f46e answers_sha256=cfa23ddf5b96dd5a15a79d54535236a10de9c712966cdd225ef23b65935aecf6 unknown_commands=0
2026-12-02 09:17:46 UTC  DONE  all conditions hold
2026-12-02 09:51:52 UTC  DONE  all conditions hold
```
