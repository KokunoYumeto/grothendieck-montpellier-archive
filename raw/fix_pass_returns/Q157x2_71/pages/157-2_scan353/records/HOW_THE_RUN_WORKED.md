# How the run worked: Q157x2_71_157-2_353

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_71_157-2_353

Page: cote 157-2, scan 353. Written by tools/done.py from out/progress.log, 2026-12-03 16:03:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| low | 6 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:35:17 UTC  PLACES  places=18 pictures=7 his=0 placed_by_map=37
2026-12-03 15:36:43 UTC  CROP  P01 P01_c01.jpg scan_box=354,93,513,160 size=700x295
2026-12-03 15:36:44 UTC  CROP  P02 P02_c01.jpg scan_box=1432,83,1663,156 size=700x221
2026-12-03 15:36:45 UTC  CROP  P03 P03_c01.jpg scan_box=461,186,662,258 size=700x251
2026-12-03 15:36:47 UTC  CROP  P06 P06_c01.jpg scan_box=971,197,1280,257 size=700x136
2026-12-03 15:36:49 UTC  CROP  P10 P10_c01.jpg scan_box=1359,356,1496,408 size=700x266
2026-12-03 15:36:50 UTC  CROP  P14 P14_c01.jpg scan_box=535,497,614,556 size=700x523
2026-12-03 15:36:52 UTC  CROP  P15 P15_c01.jpg scan_box=394,675,530,743 size=700x350 on=G03
2026-12-03 15:36:53 UTC  CROP  P16 P16_c01.jpg scan_box=1284,680,1359,752 size=700x672
2026-12-03 15:36:53 UTC  CROP  P17 P17_c01.jpg scan_box=1340,676,1571,751 size=700x227
2026-12-03 15:36:55 UTC  CROP  P20 P20_c01.jpg scan_box=249,918,396,981 size=700x300
2026-12-03 15:36:56 UTC  CROP  P21 P21_c01.jpg scan_box=651,918,755,971 size=700x357
2026-12-03 15:36:57 UTC  CROP  P22 P22_c01.jpg scan_box=886,865,1188,957 size=700x213
2026-12-03 15:36:58 UTC  CROP  P25 P25_c01.jpg scan_box=1214,1080,1362,1154 size=700x350
2026-12-03 15:36:59 UTC  CROP  P26 P26_c01.jpg scan_box=244,1196,369,1274 size=700x437
2026-12-03 15:37:00 UTC  CROP  P27 P27_c01.jpg scan_box=1325,1169,1460,1221 size=700x270
2026-12-03 15:37:01 UTC  CROP  P32 P32_c01.jpg scan_box=276,1538,427,1611 size=700x338
2026-12-03 15:37:02 UTC  CROP  P33 P33_c01.jpg scan_box=290,1634,468,1702 size=700x267
2026-12-03 15:37:04 UTC  CROP  P34 P34_c01.jpg scan_box=554,1699,723,1871 size=688x700
2026-12-03 15:37:05 UTC  CROP  X01 X01_c01.jpg scan_box=955,1897,1279,1955 size=700x125 on=G06
2026-12-03 15:38:46 UTC  READINGS  places=18 letters=18 seen_sha256=f3a7c2a199eaeb7e4c382a8314519ac60dc76fd18bcc818fcaf55a158386f312
2026-12-03 15:40:47 UTC  CROP  X02 X02_c01.jpg scan_box=533,577,703,638 size=700x251 on=G02
2026-12-03 15:40:48 UTC  CROP  P26 P26_c02.jpg scan_box=367,1171,638,1273 size=700x263
2026-12-03 15:42:32 UTC  APPLY  places=18 changed=16 page_sha256=5f0998682af31c4059ac3ac7875a4a989426301708cad0e9a0afeda8ae221cb2 answers_sha256=365461867cfaeda040a5e10afeaae91e916977e9c5c3081c9f8f812acd7433b4 unknown_commands=0
2026-12-03 15:42:33 UTC  DONE  all conditions hold
2026-12-03 16:03:15 UTC  DONE  all conditions hold
```
