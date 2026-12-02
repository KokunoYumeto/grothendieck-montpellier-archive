# How the run worked: Q18_05_18_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_05_18_005

Page: cote 18, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 10:00:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 17 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 12 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:21:41 UTC  PLACES  places=22 pictures=3 his=0 placed_by_map=26
2026-12-02 09:23:08 UTC  CROP  P02 P02_c01.jpg scan_box=1351,80,1406,147 size=575x700
2026-12-02 09:23:08 UTC  CROP  P03 P03_c01.jpg scan_box=366,169,503,219 size=700x255
2026-12-02 09:23:08 UTC  CROP  P04 P04_c01.jpg scan_box=390,214,514,260 size=700x260
2026-12-02 09:23:09 UTC  CROP  P05 P05_c01.jpg scan_box=284,262,553,321 size=700x154
2026-12-02 09:23:09 UTC  CROP  P07 P07_c01.jpg scan_box=284,317,839,374 size=700x72
2026-12-02 09:23:09 UTC  CROP  P10 P10_c01.jpg scan_box=304,467,663,524 size=700x111
2026-12-02 09:23:09 UTC  CROP  P12 P12_c01.jpg scan_box=1085,529,1308,593 size=700x201
2026-12-02 09:23:09 UTC  CROP  P13 P13_c01.jpg scan_box=1163,581,1445,649 size=700x169
2026-12-02 09:23:09 UTC  CROP  P14 P14_c01.jpg scan_box=832,627,1095,723 size=700x256
2026-12-02 09:23:10 UTC  CROP  P15 P15_c01.jpg scan_box=1293,654,1496,706 size=700x179
2026-12-02 09:23:10 UTC  CROP  P16 P16_c01.jpg scan_box=708,722,859,784 size=700x287
2026-12-02 09:23:10 UTC  CROP  P17 P17_c01.jpg scan_box=1052,745,1520,813 size=700x102
2026-12-02 09:23:10 UTC  CROP  P17 P17_c02.jpg scan_box=1050,754,1092,808 size=544x700
2026-12-02 09:23:10 UTC  CROP  P18 P18_c01.jpg scan_box=841,794,933,852 size=700x441
2026-12-02 09:23:10 UTC  CROP  P19 P19_c01.jpg scan_box=931,778,1168,848 size=700x207
2026-12-02 09:23:10 UTC  CROP  P20 P20_c01.jpg scan_box=460,882,588,936 size=700x295
2026-12-02 09:23:11 UTC  CROP  P21 P21_c01.jpg scan_box=337,995,791,1055 size=700x93
2026-12-02 09:23:11 UTC  CROP  P22 P22_c01.jpg scan_box=1219,951,1326,1001 size=700x327
2026-12-02 09:23:11 UTC  CROP  P23 P23_c01.jpg scan_box=585,1060,751,1123 size=700x266
2026-12-02 09:23:11 UTC  CROP  P24 P24_c01.jpg scan_box=1073,1028,1117,1077 size=629x700
2026-12-02 09:23:11 UTC  CROP  P25 P25_c01.jpg scan_box=258,1173,419,1256 size=700x361
2026-12-02 09:23:11 UTC  CROP  P28 P28_c01.jpg scan_box=26,2056,91,2114 size=700x625 on=page.jpg
2026-12-02 09:23:41 UTC  CROP  P17 P17_c03.jpg scan_box=1376,725,1480,798 size=700x491
2026-12-02 09:23:41 UTC  CROP  P17 P17_c04.jpg scan_box=672,755,1046,833 size=700x146
2026-12-02 09:24:25 UTC  READINGS  places=22 letters=40 seen_sha256=b0fa4bfbfc06226073765ce8d2fb2fd5c17abd83dbca5332b78d826bb632b351
2026-12-02 09:25:30 UTC  CROP  P28 P28_c02.jpg scan_box=665,750,1167,846 size=700x134 on=G03
2026-12-02 09:26:56 UTC  APPLY  places=22 changed=9 page_sha256=657f3468d193ae238b547c921c013025ec7ff9cb9a1f1d0268d49eb6d0955c0a answers_sha256=dbb17cd42ae37228981567a05110d51ceef63509665a2baf476776c753a0cfd5 unknown_commands=0
2026-12-02 09:26:56 UTC  DONE  all conditions hold
2026-12-02 09:59:26 UTC  APPLY  places=22 changed=9 page_sha256=657f3468d193ae238b547c921c013025ec7ff9cb9a1f1d0268d49eb6d0955c0a answers_sha256=739f8efaca6926dd69392ff3763c1d36b9ceb23839ddf115ddcc79a9e5616de1 unknown_commands=0
2026-12-02 09:59:26 UTC  DONE  all conditions hold
2026-12-02 10:00:32 UTC  DONE  all conditions hold
```
