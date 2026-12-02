# How the run worked: Q93_22_93_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_22_93_047

Page: cote 93, scan 47. Written by tools/done.py from out/progress.log, 2026-12-02 13:42:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:57:44 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=18
2026-12-02 12:59:14 UTC  CROP  P01 P01_c01.jpg scan_box=626,284,798,347 size=700x256
2026-12-02 12:59:15 UTC  CROP  P07 P07_c01.jpg scan_box=645,699,900,780 size=700x222
2026-12-02 12:59:15 UTC  CROP  P07 P07_c02.jpg scan_box=1208,707,1428,783 size=700x242
2026-12-02 12:59:15 UTC  CROP  P10 P10_c01.jpg scan_box=604,833,671,924 size=515x700
2026-12-02 12:59:16 UTC  CROP  P12 P12_c01.jpg scan_box=507,914,588,978 size=700x553
2026-12-02 12:59:16 UTC  CROP  P13 P13_c01.jpg scan_box=662,993,822,1073 size=700x350
2026-12-02 12:59:16 UTC  CROP  P14 P14_c01.jpg scan_box=1326,1155,1602,1217 size=700x157
2026-12-02 12:59:17 UTC  CROP  P15 P15_c01.jpg scan_box=1072,1208,1238,1283 size=700x316
2026-12-02 12:59:17 UTC  CROP  P17 P17_c01.jpg scan_box=1001,1450,1215,1527 size=700x252
2026-12-02 12:59:18 UTC  CROP  X01 X01_c01.jpg scan_box=1479,312,1714,408 size=700x286 on=G01
2026-12-02 12:59:18 UTC  CROP  X02 X02_c01.jpg scan_box=1142,632,1354,710 size=700x258 on=G02
2026-12-02 13:00:28 UTC  READINGS  places=9 letters=18 seen_sha256=4680ca22369b53154922fd06fa776428206d91f06a5a9f6af6f9fbddf2ea7504
2026-12-02 13:01:57 UTC  CROP  P05 P05_c01.jpg scan_box=1066,441,1393,498 size=700x122
2026-12-02 13:03:45 UTC  APPLY  places=9 changed=8 page_sha256=c5d080fb6cf418e6d6ba7e6f0dc30f35f15f45bacec0a37ce192d828afb3e777 answers_sha256=809c9d005df9798bcd293f7f75013d56eef51341c2ea6025adfa3355ff79e7a4 unknown_commands=0
2026-12-02 13:03:45 UTC  DONE  all conditions hold
2026-12-02 13:34:15 UTC  APPLY  places=9 changed=8 page_sha256=c5d080fb6cf418e6d6ba7e6f0dc30f35f15f45bacec0a37ce192d828afb3e777 answers_sha256=83b44fff7fd5b126a45f14cf969007244244ac508377ec5d5b05d0d310b369db unknown_commands=0
2026-12-02 13:34:15 UTC  DONE  all conditions hold
2026-12-02 13:42:24 UTC  DONE  all conditions hold
```
