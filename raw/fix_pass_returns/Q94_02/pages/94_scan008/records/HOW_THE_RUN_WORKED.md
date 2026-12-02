# How the run worked: Q94_02_94_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q94_02_94_008

Page: cote 94, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 12:58:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 5 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:13:49 UTC  PLACES  places=18 pictures=3 his=0 placed_by_map=23
2026-12-02 12:15:13 UTC  CROP  P02 P02_c01.jpg scan_box=1502,313,1618,371 size=700x350
2026-12-02 12:15:14 UTC  CROP  P03 P03_c01.jpg scan_box=993,425,1184,491 size=700x242
2026-12-02 12:15:14 UTC  CROP  P04 P04_c01.jpg scan_box=762,482,963,543 size=700x212
2026-12-02 12:15:14 UTC  CROP  P05 P05_c01.jpg scan_box=1447,619,1553,706 size=700x575
2026-12-02 12:15:15 UTC  CROP  P06 P06_c01.jpg scan_box=982,710,1207,782 size=700x224
2026-12-02 12:15:15 UTC  CROP  P07 P07_c01.jpg scan_box=435,811,694,931 size=700x324
2026-12-02 12:15:15 UTC  CROP  P08 P08_c01.jpg scan_box=1223,788,1345,870 size=700x470
2026-12-02 12:15:15 UTC  CROP  P10 P10_c01.jpg scan_box=1219,876,1393,936 size=700x241
2026-12-02 12:15:16 UTC  CROP  P11 P11_c01.jpg scan_box=865,975,974,1073 size=700x629
2026-12-02 12:15:16 UTC  CROP  P12 P12_c01.jpg scan_box=983,977,1163,1060 size=700x323
2026-12-02 12:15:16 UTC  CROP  P13 P13_c01.jpg scan_box=1400,963,1520,1041 size=700x455
2026-12-02 12:15:16 UTC  CROP  P14 P14_c01.jpg scan_box=1079,1051,1241,1116 size=700x281
2026-12-02 12:15:17 UTC  CROP  P15 P15_c01.jpg scan_box=787,1234,903,1343 size=700x658
2026-12-02 12:15:17 UTC  CROP  P16 P16_c01.jpg scan_box=699,1347,781,1435 size=652x700
2026-12-02 12:15:17 UTC  CROP  P17 P17_c01.jpg scan_box=259,1464,460,1557 size=700x324
2026-12-02 12:15:17 UTC  CROP  P18 P18_c01.jpg scan_box=472,1444,646,1543 size=700x398
2026-12-02 12:15:18 UTC  CROP  P22 P22_c01.jpg scan_box=627,1953,830,2057 size=700x359
2026-12-02 12:16:26 UTC  READINGS  places=18 letters=36 seen_sha256=82174326ce0bf592c8e83de045bb826868b3ec2a3b044ffd093e8614e5b45d87
2026-12-02 12:17:29 UTC  CROP  P15 P15_c02.jpg scan_box=642,1252,807,1343 size=700x386
2026-12-02 12:17:50 UTC  CROP  P02 P02_c02.jpg scan_box=261,394,463,469 size=700x260
2026-12-02 12:20:41 UTC  APPLY  places=18 changed=7 page_sha256=b5e69114ec3e7123a0bf37fe707abee76341b432165796a1d29e59067fdde3ac answers_sha256=fe57045bd4467ff6fea947ee13d876af61753f063fc26557e37efe703a08ca54 unknown_commands=0
2026-12-02 12:20:41 UTC  DONE  all conditions hold
2026-12-02 12:45:32 UTC  APPLY  places=18 changed=7 page_sha256=b5e69114ec3e7123a0bf37fe707abee76341b432165796a1d29e59067fdde3ac answers_sha256=ac73483b729b1ce76a60ba3b04e26080eeae42b1cda18f420e36cbbbd0e5000a unknown_commands=0
2026-12-02 12:45:32 UTC  DONE  all conditions hold
2026-12-02 12:58:20 UTC  DONE  all conditions hold
```
