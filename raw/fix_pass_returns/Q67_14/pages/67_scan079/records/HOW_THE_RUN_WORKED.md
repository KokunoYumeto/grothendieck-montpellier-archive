# How the run worked: Q67_14_67_079

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_14_67_079

Page: cote 67, scan 79. Written by tools/done.py from out/progress.log, 2026-12-02 12:17:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:55:57 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=22
2026-12-02 11:57:09 UTC  CROP  P03 P03_c01.jpg scan_box=1380,54,1675,177 size=700x292
2026-12-02 11:57:09 UTC  CROP  P04 P04_c01.jpg scan_box=571,190,696,261 size=700x398
2026-12-02 11:57:10 UTC  CROP  P06 P06_c01.jpg scan_box=1195,289,1425,392 size=700x313
2026-12-02 11:57:10 UTC  CROP  P07 P07_c01.jpg scan_box=1435,306,1572,378 size=700x368
2026-12-02 11:57:10 UTC  CROP  P08 P08_c01.jpg scan_box=858,401,1243,491 size=700x164
2026-12-02 11:57:10 UTC  CROP  P09 P09_c01.jpg scan_box=264,752,371,874 size=614x700
2026-12-02 11:57:10 UTC  CROP  P10 P10_c01.jpg scan_box=451,782,883,880 size=700x159
2026-12-02 11:57:11 UTC  CROP  P12 P12_c01.jpg scan_box=247,1054,529,1143 size=700x221
2026-12-02 11:57:11 UTC  CROP  P13 P13_c01.jpg scan_box=652,1028,790,1120 size=700x467
2026-12-02 11:57:11 UTC  CROP  P15 P15_c01.jpg scan_box=396,1132,783,1271 size=700x251
2026-12-02 11:57:11 UTC  CROP  P16 P16_c01.jpg scan_box=1248,1111,1630,1246 size=700x247
2026-12-02 11:57:11 UTC  CROP  P17 P17_c01.jpg scan_box=1186,1271,1384,1347 size=700x269
2026-12-02 11:57:11 UTC  CROP  P18 P18_c01.jpg scan_box=1210,1630,1299,1712 size=700x645
2026-12-02 11:57:12 UTC  CROP  P19 P19_c01.jpg scan_box=527,1896,768,2001 size=700x305
2026-12-02 11:57:12 UTC  CROP  P20 P20_c01.jpg scan_box=826,1882,1035,1974 size=700x308
2026-12-02 11:57:12 UTC  CROP  P21 P21_c01.jpg scan_box=943,2134,1195,2200 size=700x183
2026-12-02 11:57:12 UTC  CROP  P22 P22_c01.jpg scan_box=1418,2207,1576,2278 size=700x315
2026-12-02 11:58:59 UTC  CROP  P12 P12_c02.jpg scan_box=1256,644,1545,769 size=700x303 on=G02
2026-12-02 11:59:00 UTC  READINGS  places=17 letters=33 seen_sha256=fa4be98519f27416f6105551a09255f4bcaa1f4413afe8131036d6a062783c5f
2026-12-02 12:03:07 UTC  APPLY  places=17 changed=7 page_sha256=1eaebab16f5f759876c4f0755eeb1777f3fbd01da554fd875b00bd096227cddb answers_sha256=4f1489378de159940daa5366284782343ab15b8f91d34437fe1278df7eb98117 unknown_commands=0
2026-12-02 12:03:07 UTC  DONE  all conditions hold
2026-12-02 12:13:37 UTC  APPLY  places=17 changed=8 page_sha256=ba284f1a0d529a44bd47311fb3c227ce0175e9e34d76319c6344e83c8efe2198 answers_sha256=1478ee6505a948c10967b130faa94d0be428a17c9aa0bb59bfe10b813dd0c771 unknown_commands=0
2026-12-02 12:13:38 UTC  DONE  all conditions hold
2026-12-02 12:17:02 UTC  DONE  all conditions hold
```
