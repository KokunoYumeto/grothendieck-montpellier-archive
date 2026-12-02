# How the run worked: Q91_07_91_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_07_91_053

Page: cote 91, scan 53. Written by tools/done.py from out/progress.log, 2026-12-02 09:58:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 8 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:43:51 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=20
2026-12-02 09:45:35 UTC  CROP  P05 P05_c01.jpg scan_box=1203,446,1428,541 size=700x296
2026-12-02 09:45:35 UTC  CROP  P06 P06_c01.jpg scan_box=346,646,498,725 size=700x364
2026-12-02 09:45:35 UTC  CROP  P07 P07_c01.jpg scan_box=349,749,456,823 size=700x484
2026-12-02 09:45:35 UTC  CROP  P08 P08_c01.jpg scan_box=907,741,1097,837 size=700x354
2026-12-02 09:45:35 UTC  CROP  P08 P08_c02.jpg scan_box=1123,760,1518,875 size=700x204
2026-12-02 09:45:35 UTC  CROP  P11 P11_c01.jpg scan_box=369,1044,570,1132 size=700x306 on=G03
2026-12-02 09:45:36 UTC  CROP  P12 P12_c01.jpg scan_box=1137,1057,1263,1140 size=700x461
2026-12-02 09:45:36 UTC  CROP  P13 P13_c01.jpg scan_box=379,1140,478,1216 size=700x537
2026-12-02 09:45:36 UTC  CROP  P15 P15_c01.jpg scan_box=1183,1141,1358,1211 size=700x280
2026-12-02 09:45:36 UTC  CROP  P17 P17_c01.jpg scan_box=1180,1199,1592,1290 size=700x155
2026-12-02 09:45:36 UTC  CROP  P18 P18_c01.jpg scan_box=968,1358,1240,1450 size=700x237
2026-12-02 09:45:36 UTC  CROP  P18 P18_c02.jpg scan_box=1366,1363,1662,1477 size=700x270
2026-12-02 09:45:36 UTC  CROP  P19 P19_c01.jpg scan_box=386,1454,878,1537 size=700x118
2026-12-02 09:45:37 UTC  CROP  P20 P20_c01.jpg scan_box=535,1682,940,1784 size=700x176
2026-12-02 09:47:44 UTC  CROP  P17 P17_c02.jpg scan_box=1269,1210,1363,1270 size=700x447
2026-12-02 09:48:28 UTC  READINGS  places=14 letters=28 seen_sha256=ebc4eed2662afe51d909d44ab237d9d076f0520267198443fe46c809789bab8d
2026-12-02 09:50:04 UTC  CROP  P08 P08_c03.jpg scan_box=1430,798,1506,868 size=700x645
2026-12-02 09:52:33 UTC  APPLY  places=14 changed=4 page_sha256=56fdc6f19252e1149258858d65775408f8fbd7ba2faddf913d804e4ffff8337d answers_sha256=4f8e1c98f5dbfcbac97eef19b80c11375591eed64c9c45bf0cb919fb7076043f unknown_commands=0
2026-12-02 09:52:33 UTC  DONE  all conditions hold
2026-12-02 09:56:39 UTC  DONE  all conditions hold
2026-12-02 09:58:02 UTC  DONE  all conditions hold
```
