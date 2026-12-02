# How the run worked: Q7_51_7_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q7_51_7_054

Page: cote 7, scan 54. Written by tools/done.py from out/progress.log, 2026-12-02 13:28:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:54:45 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=17
2026-12-02 12:56:04 UTC  CROP  P01 P01_c01.jpg scan_box=607,54,1155,156 size=700x130
2026-12-02 12:56:05 UTC  CROP  P02 P02_c01.jpg scan_box=1221,338,1620,425 size=700x153
2026-12-02 12:56:05 UTC  CROP  P03 P03_c01.jpg scan_box=733,520,1074,613 size=700x191
2026-12-02 12:56:05 UTC  CROP  P04 P04_c01.jpg scan_box=1168,517,1306,612 size=700x482
2026-12-02 12:56:06 UTC  CROP  P06 P06_c01.jpg scan_box=744,665,988,782 size=700x336
2026-12-02 12:56:06 UTC  CROP  P07 P07_c01.jpg scan_box=1354,688,1490,761 size=700x376
2026-12-02 12:56:06 UTC  CROP  P08 P08_c01.jpg scan_box=758,851,1047,939 size=700x213
2026-12-02 12:56:07 UTC  CROP  P10 P10_c01.jpg scan_box=990,1032,1346,1129 size=700x191
2026-12-02 12:56:07 UTC  CROP  P11 P11_c01.jpg scan_box=316,1148,668,1249 size=700x201
2026-12-02 12:56:07 UTC  CROP  P11 P11_c02.jpg scan_box=710,1170,1015,1244 size=700x170
2026-12-02 12:56:08 UTC  CROP  P13 P13_c01.jpg scan_box=1248,1318,1647,1401 size=700x146
2026-12-02 12:56:08 UTC  CROP  P14 P14_c01.jpg scan_box=822,1374,942,1448 size=700x432
2026-12-02 12:56:08 UTC  CROP  P17 P17_c01.jpg scan_box=1467,1751,1594,1819 size=700x375
2026-12-02 12:56:08 UTC  CROP  P18 P18_c01.jpg scan_box=337,572,619,883 size=635x700 on=G02
2026-12-02 12:57:25 UTC  CROP  X01 X01_c01.jpg scan_box=1154,963,1392,1074 size=700x326 on=G03
2026-12-02 12:58:15 UTC  READINGS  places=13 letters=24 seen_sha256=ca1744152aa5cd3f3a9a9b7ece541f76af2df94eb9ec69dcac2d49f692471cc4
2026-12-02 13:00:14 UTC  CROP  P18 P18_c02.jpg scan_box=515,711,620,810 size=700x660 on=G02
2026-12-02 13:01:28 UTC  APPLY  places=13 changed=9 page_sha256=626ab6086e46157b6356f4086f75ad47ec397ba5cff1e7ec9b88998e8aa9227b answers_sha256=5707f2a809237720761a87f8daf13abe914ea6a671ee51b06a252c1f6a631606 unknown_commands=0
2026-12-02 13:01:28 UTC  DONE  all conditions hold
2026-12-02 13:03:27 UTC  APPLY  places=13 changed=9 page_sha256=7ea9d55e7cb2b16a3da4762b7c32224ca957e8a1186bc0fb2ce42a46730e717b answers_sha256=b4747ccc58667f448107e612c617aaa6432f2bc06faa2c0aed4c7725b6277ccc unknown_commands=0
2026-12-02 13:03:27 UTC  DONE  all conditions hold
2026-12-02 13:17:30 UTC  APPLY  places=13 changed=9 page_sha256=7ea9d55e7cb2b16a3da4762b7c32224ca957e8a1186bc0fb2ce42a46730e717b answers_sha256=b03b1dc90904585fd031b51ad83d66b80f0fb94e75d248637f3eefc6a8a26d76 unknown_commands=0
2026-12-02 13:17:30 UTC  DONE  all conditions hold
2026-12-02 13:28:35 UTC  DONE  all conditions hold
```
