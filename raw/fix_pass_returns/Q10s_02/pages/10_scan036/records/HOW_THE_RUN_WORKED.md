# How the run worked: Q10s_02_10_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_02_10_036

Page: cote 10, scan 36. Written by tools/done.py from out/progress.log, 2026-12-02 15:50:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:44:40 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=17
2026-12-02 15:45:37 UTC  CROP  P07 P07_c01.jpg scan_box=1001,176,1240,250 size=700x217
2026-12-02 15:45:37 UTC  CROP  P09 P09_c01.jpg scan_box=407,399,663,475 size=700x208
2026-12-02 15:45:38 UTC  CROP  P10 P10_c01.jpg scan_box=810,638,874,679 size=700x448
2026-12-02 15:45:38 UTC  CROP  P11 P11_c01.jpg scan_box=1186,777,1301,829 size=700x317
2026-12-02 15:45:38 UTC  CROP  P11 P11_c02.jpg scan_box=957,916,1429,975 size=700x88
2026-12-02 15:45:38 UTC  CROP  P12 P12_c01.jpg scan_box=929,1457,1008,1514 size=700x505
2026-12-02 15:45:38 UTC  CROP  P15 P15_c01.jpg scan_box=866,1573,1031,1631 size=700x246
2026-12-02 15:45:39 UTC  CROP  P16 P16_c01.jpg scan_box=1579,1720,1678,1762 size=700x297 on=page.jpg
2026-12-02 15:46:37 UTC  READINGS  places=7 letters=9 seen_sha256=f2931816abc6173b84f373788d82d8d5dd4b0d0f5dd23b25c3446f0aa8133055
2026-12-02 15:48:26 UTC  CROP  P09 P09_c02.jpg scan_box=1157,334,1644,380 size=700x66 on=G01
2026-12-02 15:48:26 UTC  CROP  P12 P12_c02.jpg scan_box=759,1234,1128,1310 size=700x144 on=page.jpg
2026-12-02 15:49:15 UTC  CROP  P12 P12_c03.jpg scan_box=1116,1245,1306,1310 size=700x239 on=page.jpg
2026-12-02 15:50:15 UTC  APPLY  places=7 changed=1 page_sha256=76a2ca3f3177483b3155f9b7f1480abbc04b16065b54614ce760a440671ac4b1 answers_sha256=2d5a5b5d6938d280fc74adce3d11c19c9a58b859a55c8ceae0bb682f536d1b08 unknown_commands=0
2026-12-02 15:50:15 UTC  DONE  all conditions hold
```
