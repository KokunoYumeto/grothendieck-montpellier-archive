# How the run worked: Q156x9_07_156-9_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_07_156-9_035

Page: cote 156-9, scan 35. Written by tools/done.py from out/progress.log, 2026-12-03 12:50:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:35:56 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=27
2026-12-03 12:36:42 UTC  CROP  P04 P04_c01.jpg scan_box=585,403,747,498 size=700x410
2026-12-03 12:36:42 UTC  CROP  P04 P04_c02.jpg scan_box=1106,386,1273,496 size=700x461
2026-12-03 12:36:42 UTC  CROP  P04 P04_c03.jpg scan_box=1282,375,1622,492 size=700x241
2026-12-03 12:36:42 UTC  CROP  P07 P07_c01.jpg scan_box=741,522,1071,620 size=700x208
2026-12-03 12:36:42 UTC  CROP  P09 P09_c01.jpg scan_box=273,704,513,816 size=700x327
2026-12-03 12:36:42 UTC  CROP  P10 P10_c01.jpg scan_box=977,694,1105,792 size=700x536
2026-12-03 12:36:43 UTC  CROP  P11 P11_c01.jpg scan_box=1327,677,1520,780 size=700x374
2026-12-03 12:36:43 UTC  CROP  P13 P13_c01.jpg scan_box=295,887,593,991 size=700x244
2026-12-03 12:36:43 UTC  CROP  P14 P14_c01.jpg scan_box=683,884,953,976 size=700x239
2026-12-03 12:36:43 UTC  CROP  P18 P18_c01.jpg scan_box=1390,974,1596,1060 size=700x292
2026-12-03 12:36:43 UTC  CROP  P19 P19_c01.jpg scan_box=294,1052,820,1158 size=700x141
2026-12-03 12:36:43 UTC  CROP  P20 P20_c01.jpg scan_box=506,1264,697,1351 size=700x319
2026-12-03 12:36:43 UTC  CROP  P23 P23_c01.jpg scan_box=811,1566,1076,1635 size=700x182
2026-12-03 12:36:44 UTC  CROP  P24 P24_c01.jpg scan_box=446,1851,707,1941 size=700x241
2026-12-03 12:36:44 UTC  CROP  P25 P25_c01.jpg scan_box=329,1989,491,2042 size=700x229
2026-12-03 12:36:44 UTC  CROP  P27 P27_c01.jpg scan_box=626,2178,1035,2280 size=700x175
2026-12-03 12:36:44 UTC  CROP  P27 P27_c02.jpg scan_box=1256,2166,1584,2280 size=700x243
2026-12-03 12:37:50 UTC  READINGS  places=14 letters=27 seen_sha256=325ecd15cb869d59a5be83c047659c1c22c9a3f4095c97e82544803948337a07
2026-12-03 12:39:07 UTC  CROP  X01 X01_c01.jpg scan_box=275,813,495,874 size=700x194 on=G03
2026-12-03 12:40:23 UTC  APPLY  places=14 changed=8 page_sha256=6296e76c4bb93fddb81fb912532e2d712942d89d1da23238bc46873484cdd8db answers_sha256=978d7f5b49d02f1a50bd8cd812715b070f22007bf2df57d35a638b174b8af806 unknown_commands=0
2026-12-03 12:40:23 UTC  DONE  all conditions hold
2026-12-03 12:50:26 UTC  DONE  all conditions hold
```
