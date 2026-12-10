Instructions for every item: Answer with only the final answer, nothing else.

### ITEM aggregation-2-10
Table orders:
id | region | status | channel | amount
100 | north | refunded | web | 14
101 | south | refunded | web | 20
102 | west | paid | web | 25
103 | west | refunded | store | 4
104 | north | paid | store | 1
105 | north | paid | store | 7
106 | west | paid | web | 29
107 | north | paid | store | 29
108 | north | paid | web | 24
109 | east | paid | web | 27
110 | east | refunded | store | 2
111 | east | paid | web | 27

What does this query return? (0 if no rows match)
SELECT SUM(amount) FROM orders WHERE status = 'paid' AND region = 'east'

### ITEM aggregation-2-11
Table orders:
id | region | status | channel | amount
100 | east | refunded | store | 16
101 | south | paid | web | 14
102 | west | refunded | store | 13
103 | east | paid | store | 2
104 | north | paid | web | 5
105 | north | refunded | web | 23
106 | west | paid | web | 7
107 | south | paid | web | 24
108 | north | refunded | web | 13
109 | north | refunded | web | 16
110 | east | paid | store | 7
111 | west | refunded | store | 10

What does this query return? (0 if no rows match)
SELECT SUM(amount) FROM orders WHERE status = 'paid' AND region = 'west'

### ITEM aggregation-2-12
Table orders:
id | region | status | channel | amount
100 | north | paid | web | 15
101 | north | refunded | store | 16
102 | east | paid | store | 9
103 | west | paid | web | 15
104 | west | paid | web | 25
105 | west | refunded | web | 11
106 | south | refunded | web | 22
107 | north | refunded | web | 10
108 | west | paid | store | 7
109 | north | paid | web | 24
110 | north | refunded | web | 13
111 | west | paid | store | 15

What does this query return? (0 if no rows match)
SELECT SUM(amount) FROM orders WHERE status = 'paid' AND region = 'south'

### ITEM aggregation-2-13
Table orders:
id | region | status | channel | amount
100 | north | refunded | store | 8
101 | east | paid | web | 7
102 | west | refunded | web | 18
103 | west | refunded | store | 10
104 | south | paid | store | 15
105 | east | paid | web | 2
106 | east | paid | web | 9
107 | north | paid | web | 14
108 | north | paid | web | 12
109 | west | paid | web | 10
110 | east | paid | store | 14
111 | west | refunded | web | 2

What does this query return? (0 if no rows match)
SELECT SUM(amount) FROM orders WHERE status = 'paid' AND region = 'east'

### ITEM aggregation-2-14
Table orders:
id | region | status | channel | amount
100 | south | paid | store | 2
101 | north | paid | web | 15
102 | east | paid | store | 3
103 | east | paid | store | 13
104 | west | paid | web | 2
105 | north | refunded | store | 28
106 | south | refunded | store | 12
107 | south | paid | web | 1
108 | north | paid | web | 26
109 | north | paid | store | 21
110 | north | refunded | web | 18
111 | west | refunded | web | 26

What does this query return? (0 if no rows match)
SELECT SUM(amount) FROM orders WHERE status = 'paid' AND region = 'north'

### ITEM aggregation-2-15
Table orders:
id | region | status | channel | amount
100 | south | paid | store | 4
101 | west | refunded | web | 10
102 | west | paid | web | 27
103 | north | refunded | web | 1
104 | east | paid | store | 30
105 | north | paid | store | 17
106 | west | paid | web | 24
107 | west | paid | store | 19
108 | south | paid | web | 25
109 | south | paid | web | 9
110 | west | paid | web | 22
111 | east | refunded | web | 6

What does this query return? (0 if no rows match)
SELECT SUM(amount) FROM orders WHERE status = 'paid' AND region = 'west'

### ITEM aggregation-2-16
Table orders:
id | region | status | channel | amount
100 | east | paid | web | 13
101 | east | paid | web | 9
102 | east | paid | store | 2
103 | south | refunded | store | 22
104 | south | refunded | store | 30
105 | north | paid | store | 15
106 | east | refunded | store | 4
107 | east | paid | store | 2
108 | north | paid | web | 1
109 | west | refunded | store | 14
110 | west | paid | web | 11
111 | south | refunded | store | 2

What does this query return? (0 if no rows match)
SELECT SUM(amount) FROM orders WHERE status = 'paid' AND region = 'west'

### ITEM aggregation-2-17
Table orders:
id | region | status | channel | amount
100 | north | refunded | store | 6
101 | south | paid | store | 7
102 | west | paid | web | 14
103 | west | refunded | store | 8
104 | south | refunded | web | 9
105 | west | paid | web | 4
106 | east | refunded | store | 2
107 | east | refunded | store | 8
108 | east | paid | web | 29
109 | west | refunded | store | 24
110 | north | paid | web | 24
111 | north | paid | store | 10

What does this query return? (0 if no rows match)
SELECT SUM(amount) FROM orders WHERE status = 'paid' AND region = 'east'

### ITEM aggregation-2-18
Table orders:
id | region | status | channel | amount
100 | west | paid | web | 21
101 | south | refunded | store | 12
102 | north | paid | web | 26
103 | east | paid | web | 15
104 | west | paid | store | 18
105 | west | paid | store | 3
106 | north | refunded | store | 9
107 | west | paid | web | 18
108 | east | paid | web | 6
109 | east | refunded | web | 10
110 | north | paid | web | 28
111 | north | refunded | web | 7

What does this query return? (0 if no rows match)
SELECT SUM(amount) FROM orders WHERE status = 'paid' AND region = 'east'

### ITEM aggregation-2-19
Table orders:
id | region | status | channel | amount
100 | north | refunded | store | 7
101 | south | refunded | store | 8
102 | east | paid | web | 9
103 | east | paid | store | 8
104 | east | paid | web | 19
105 | east | paid | web | 13
106 | west | paid | store | 19
107 | north | refunded | web | 14
108 | west | paid | store | 2
109 | east | paid | web | 1
110 | south | refunded | store | 16
111 | north | paid | web | 23

What does this query return? (0 if no rows match)
SELECT SUM(amount) FROM orders WHERE status = 'paid' AND region = 'west'

### ITEM aggregation-3-0
Table orders:
id | region | status | channel | amount
100 | west | refunded | web | 21
101 | west | paid | store | 1
102 | west | paid | store | 6
103 | west | refunded | store | 22
104 | west | paid | web | 4
105 | south | paid | web | 23
106 | west | refunded | web | 10
107 | east | paid | web | 28
108 | east | paid | web | 15
109 | east | paid | web | 27
110 | north | refunded | store | 14
111 | east | refunded | web | 21

What does this query return? (0 if no rows match)
SELECT SUM(amount) FROM orders WHERE status = 'paid' AND region = 'north' AND channel = 'store'

### ITEM aggregation-3-1
Table orders:
id | region | status | channel | amount
100 | east | refunded | web | 4
101 | north | refunded | store | 26
102 | south | refunded | web | 29
103 | west | refunded | store | 30
104 | east | paid | web | 30
105 | west | paid | web | 8
106 | west | refunded | web | 26
107 | south | paid | web | 21
108 | north | refunded | store | 30
109 | south | refunded | web | 13
110 | south | refunded | store | 23
111 | east | paid | web | 15

What does this query return? (0 if no rows match)
SELECT SUM(amount) FROM orders WHERE status = 'paid' AND region = 'east' AND channel = 'web'

### ITEM aggregation-3-2
Table orders:
id | region | status | channel | amount
100 | south | refunded | store | 25
101 | south | refunded | web | 15
102 | east | paid | store | 24
103 | east | paid | web | 7
104 | north | paid | web | 12
105 | south | refunded | store | 24
106 | north | paid | store | 22
107 | east | refunded | web | 23
108 | west | refunded | store | 18
109 | east | paid | web | 2
110 | east | refunded | web | 25
111 | north | refunded | store | 9

What does this query return? (0 if no rows match)
SELECT SUM(amount) FROM orders WHERE status = 'paid' AND region = 'south' AND channel = 'web'

### ITEM aggregation-3-3
Table orders:
id | region | status | channel | amount
100 | east | refunded | web | 1
101 | west | refunded | store | 2
102 | east | refunded | store | 16
103 | west | refunded | web | 28
104 | east | refunded | store | 30
105 | north | paid | web | 27
106 | north | refunded | web | 16
107 | west | paid | web | 8
108 | north | paid | web | 15
109 | south | paid | web | 3
110 | west | paid | web | 17
111 | north | paid | web | 7

What does this query return? (0 if no rows match)
SELECT SUM(amount) FROM orders WHERE status = 'paid' AND region = 'west' AND channel = 'store'

### ITEM aggregation-3-4
Table orders:
id | region | status | channel | amount
100 | east | paid | store | 6
101 | north | refunded | web | 17
102 | south | refunded | web | 2
103 | east | refunded | store | 22
104 | east | paid | web | 18
105 | north | refunded | web | 27
106 | north | paid | web | 8
107 | north | paid | web | 24
108 | north | paid | store | 17
109 | south | paid | web | 13
110 | north | refunded | web | 10
111 | west | paid | web | 16

What does this query return? (0 if no rows match)
SELECT SUM(amount) FROM orders WHERE status = 'paid' AND region = 'north' AND channel = 'web'

### ITEM aggregation-3-5
Table orders:
id | region | status | channel | amount
100 | west | paid | web | 21
101 | south | paid | web | 27
102 | north | paid | web | 21
103 | north | refunded | store | 7
104 | north | refunded | web | 10
105 | north | refunded | web | 26
106 | east | refunded | web | 20
107 | west | refunded | store | 10
108 | west | paid | web | 20
109 | south | refunded | store | 29
110 | north | paid | web | 19
111 | north | paid | web | 1

What does this query return? (0 if no rows match)
SELECT SUM(amount) FROM orders WHERE status = 'paid' AND region = 'south' AND channel = 'web'

### ITEM aggregation-3-6
Table orders:
id | region | status | channel | amount
100 | north | refunded | store | 28
101 | east | paid | web | 27
102 | west | refunded | web | 28
103 | north | paid | web | 25
104 | west | paid | store | 11
105 | north | refunded | web | 1
106 | west | paid | web | 22
107 | north | paid | store | 27
108 | south | refunded | store | 21
109 | south | paid | store | 10
110 | east | paid | store | 22
111 | north | paid | web | 9

What does this query return? (0 if no rows match)
SELECT SUM(amount) FROM orders WHERE status = 'paid' AND region = 'west' AND channel = 'store'

### ITEM aggregation-3-7
Table orders:
id | region | status | channel | amount
100 | east | paid | web | 4
101 | south | refunded | web | 21
102 | west | paid | web | 29
103 | west | refunded | store | 25
104 | east | paid | web | 30
105 | west | refunded | web | 14
106 | east | refunded | store | 1
107 | south | refunded | store | 15
108 | north | paid | web | 6
109 | south | paid | web | 19
110 | south | paid | store | 4
111 | west | refunded | web | 8

What does this query return? (0 if no rows match)
SELECT SUM(amount) FROM orders WHERE status = 'paid' AND region = 'north' AND channel = 'store'

### ITEM aggregation-3-8
Table orders:
id | region | status | channel | amount
100 | south | refunded | store | 4
101 | north | refunded | store | 18
102 | north | refunded | web | 2
103 | north | refunded | web | 21
104 | south | refunded | store | 4
105 | north | refunded | store | 14
106 | west | refunded | web | 14
107 | south | refunded | web | 10
108 | south | refunded | store | 29
109 | south | paid | web | 21
110 | east | refunded | store | 15
111 | south | refunded | store | 3

What does this query return? (0 if no rows match)
SELECT SUM(amount) FROM orders WHERE status = 'paid' AND region = 'south' AND channel = 'store'

### ITEM aggregation-3-9
Table orders:
id | region | status | channel | amount
100 | west | paid | web | 10
101 | south | paid | store | 12
102 | east | paid | web | 4
103 | west | paid | web | 27
104 | east | paid | store | 23
105 | north | paid | store | 14
106 | west | refunded | web | 17
107 | south | refunded | store | 14
108 | west | refunded | web | 6
109 | west | paid | store | 3
110 | north | paid | web | 14
111 | west | paid | web | 6

What does this query return? (0 if no rows match)
SELECT SUM(amount) FROM orders WHERE status = 'paid' AND region = 'south' AND channel = 'store'

### ITEM aggregation-3-10
Table orders:
id | region | status | channel | amount
100 | east | refunded | store | 14
101 | east | paid | web | 6
102 | north | refunded | store | 15
103 | north | refunded | web | 3
104 | west | paid | store | 14
105 | south | paid | web | 20
106 | west | refunded | store | 8
107 | south | refunded | web | 3
108 | west | paid | store | 2
109 | east | paid | store | 4
110 | west | refunded | store | 8
111 | north | refunded | store | 8

What does this query return? (0 if no rows match)
SELECT SUM(amount) FROM orders WHERE status = 'paid' AND region = 'east' AND channel = 'web'

### ITEM aggregation-3-11
Table orders:
id | region | status | channel | amount
100 | north | refunded | web | 13
101 | north | paid | store | 8
102 | east | refunded | store | 17
103 | south | refunded | store | 21
104 | east | paid | web | 10
105 | west | paid | web | 24
106 | west | refunded | web | 18
107 | north | refunded | web | 21
108 | north | refunded | web | 3
109 | north | paid | store | 2
110 | east | paid | store | 29
111 | west | paid | web | 13

What does this query return? (0 if no rows match)
SELECT SUM(amount) FROM orders WHERE status = 'paid' AND region = 'north' AND channel = 'web'

### ITEM aggregation-3-12
Table orders:
id | region | status | channel | amount
100 | south | refunded | store | 24
101 | east | paid | web | 29
102 | south | paid | web | 27
103 | west | paid | web | 11
104 | east | refunded | store | 9
105 | west | refunded | store | 13
106 | east | paid | store | 20
107 | north | paid | web | 21
108 | south | refunded | web | 13
109 | west | paid | store | 10
110 | west | paid | store | 24
111 | west | refunded | store | 15

What does this query return? (0 if no rows match)
SELECT SUM(amount) FROM orders WHERE status = 'paid' AND region = 'east' AND channel = 'web'

### ITEM aggregation-3-13
Table orders:
id | region | status | channel | amount
100 | east | refunded | web | 22
101 | north | paid | store | 13
102 | east | paid | store | 15
103 | north | paid | store | 28
104 | north | refunded | store | 29
105 | north | paid | web | 1
106 | south | paid | store | 23
107 | north | refunded | web | 27
108 | north | refunded | store | 10
109 | north | refunded | web | 20
110 | north | refunded | web | 3
111 | east | refunded | web | 23

What does this query return? (0 if no rows match)
SELECT SUM(amount) FROM orders WHERE status = 'paid' AND region = 'north' AND channel = 'store'

### ITEM aggregation-3-14
Table orders:
id | region | status | channel | amount
100 | west | paid | store | 4
101 | west | refunded | web | 28
102 | west | refunded | web | 28
103 | west | refunded | web | 19
104 | south | paid | store | 23
105 | south | paid | store | 30
106 | east | paid | store | 29
107 | east | paid | store | 30
108 | west | refunded | web | 6
109 | east | paid | store | 25
110 | north | paid | web | 17
111 | east | refunded | web | 4

What does this query return? (0 if no rows match)
SELECT SUM(amount) FROM orders WHERE status = 'paid' AND region = 'west' AND channel = 'store'

### ITEM aggregation-3-15
Table orders:
id | region | status | channel | amount
100 | north | paid | store | 3
101 | north | paid | store | 12
102 | north | paid | store | 12
103 | east | refunded | store | 4
104 | west | refunded | web | 15
105 | north | refunded | store | 15
106 | west | refunded | web | 16
107 | south | refunded | web | 27
108 | west | refunded | store | 17
109 | west | paid | web | 17
110 | north | refunded | store | 15
111 | south | refunded | store | 16

What does this query return? (0 if no rows match)
SELECT SUM(amount) FROM orders WHERE status = 'paid' AND region = 'west' AND channel = 'web'

### ITEM aggregation-3-16
Table orders:
id | region | status | channel | amount
100 | north | refunded | store | 8
101 | east | paid | store | 30
102 | east | refunded | store | 20
103 | west | paid | web | 22
104 | east | refunded | store | 20
105 | west | paid | store | 26
106 | west | paid | web | 9
107 | east | paid | store | 8
108 | west | paid | store | 25
109 | south | refunded | store | 11
110 | west | paid | store | 28
111 | north | refunded | web | 11

What does this query return? (0 if no rows match)
SELECT SUM(amount) FROM orders WHERE status = 'paid' AND region = 'east' AND channel = 'store'

### ITEM aggregation-3-17
Table orders:
id | region | status | channel | amount
100 | south | refunded | store | 14
101 | south | refunded | web | 27
102 | east | refunded | web | 5
103 | east | paid | web | 13
104 | south | refunded | web | 29
105 | west | refunded | web | 16
106 | west | paid | web | 17
107 | west | paid | store | 12
108 | south | paid | store | 12
109 | north | paid | web | 12
110 | north | refunded | store | 19
111 | south | refunded | web | 1

What does this query return? (0 if no rows match)
SELECT SUM(amount) FROM orders WHERE status = 'paid' AND region = 'west' AND channel = 'web'

### ITEM aggregation-3-18
Table orders:
id | region | status | channel | amount
100 | south | paid | store | 11
101 | south | paid | store | 18
102 | north | paid | web | 29
103 | east | paid | store | 27
104 | east | refunded | web | 25
105 | west | refunded | web | 20
106 | north | refunded | store | 4
107 | south | refunded | store | 28
108 | east | paid | web | 17
109 | south | paid | store | 2
110 | east | refunded | web | 7
111 | east | refunded | web | 4

What does this query return? (0 if no rows match)
SELECT SUM(amount) FROM orders WHERE status = 'paid' AND region = 'north' AND channel = 'web'

### ITEM aggregation-3-19
Table orders:
id | region | status | channel | amount
100 | north | refunded | store | 18
101 | north | refunded | store | 5
102 | south | paid | web | 9
103 | north | paid | web | 5
104 | north | refunded | web | 10
105 | west | refunded | store | 16
106 | east | refunded | store | 23
107 | south | paid | store | 23
108 | east | paid | web | 25
109 | east | refunded | store | 29
110 | south | paid | web | 24
111 | west | refunded | store | 9

What does this query return? (0 if no rows match)
SELECT SUM(amount) FROM orders WHERE status = 'paid' AND region = 'north' AND channel = 'web'

### ITEM rule_induction-1-0
A legacy system transforms product codes with a fixed hidden rule. Examples:
HSNW91 -> W91HSN
ORVV66 -> V66ORV
ZHYI70 -> I70ZHY
EWWI71 -> I71EWW
JSGS21 -> S21JSG
ESPO55 -> O55ESP

Apply the same rule:
SZYB86 ->

### ITEM rule_induction-1-1
A legacy system transforms product codes with a fixed hidden rule. Examples:
QCRK78 -> QQCRK78
TELV08 -> TTELV08
MSXH67 -> MMSXH67
ESKZ27 -> EESKZ27
CWLS90 -> CCWLS90
XDLS11 -> XXDLS11

Apply the same rule:
ZTIN41 ->

### ITEM rule_induction-1-2
A legacy system transforms product codes with a fixed hidden rule. Examples:
TJQE73 -> 37EQJT
LKXC39 -> 93CXKL
GYJB28 -> 82BJYG
DFES10 -> 01SEFD
ISUC18 -> 81CUSI
THKM40 -> 04MKHT

Apply the same rule:
XUHT48 ->

### ITEM rule_induction-1-3
A legacy system transforms product codes with a fixed hidden rule. Examples:
TOBN99 -> N99TOB
HENE66 -> E66HEN
GVMV73 -> V73GVM
HOOQ13 -> Q13HOO
ZZOY61 -> Y61ZZO
VXZL71 -> L71VXZ

Apply the same rule:
VXTS75 ->

### ITEM rule_induction-1-4
A legacy system transforms product codes with a fixed hidden rule. Examples:
IOHH04 -> IIOHH04
GIZO80 -> GGIZO80
TEYV13 -> TTEYV13
NGXT92 -> NNGXT92
ZXTB40 -> ZZXTB40
ZJUM56 -> ZZJUM56

Apply the same rule:
ALKD10 ->

### ITEM rule_induction-1-5
A legacy system transforms product codes with a fixed hidden rule. Examples:
YFPO50 -> ZGQP50
UXEO84 -> VYFP84
NVFM14 -> OWGN14
WODT85 -> XPEU85
OYCY19 -> PZDZ19
RAZS78 -> SBAT78

Apply the same rule:
URCX67 ->

### ITEM rule_induction-1-6
A legacy system transforms product codes with a fixed hidden rule. Examples:
QOYJ06 -> 60JYOQ
ZHXX13 -> 31XXHZ
KSTN20 -> 02NTSK
XPNE70 -> 07ENPX
DHFS12 -> 21SFHD
IFTE41 -> 14ETFI

Apply the same rule:
LEPW52 ->

### ITEM rule_induction-1-7
A legacy system transforms product codes with a fixed hidden rule. Examples:
VVPX35 -> WWQY35
AIVW97 -> BJWX97
LSQQ96 -> MTRR96
BLWM87 -> CMXN87
ARQL12 -> BSRM12
UYHM50 -> VZIN50

Apply the same rule:
HLJC21 ->

### ITEM rule_induction-1-8
A legacy system transforms product codes with a fixed hidden rule. Examples:
CWTM02 -> CCWTM02
DEHB33 -> DDEHB33
KYJW08 -> KKYJW08
BBNA87 -> BBBNA87
FNNK33 -> FFNNK33
ZJBU58 -> ZZJBU58

Apply the same rule:
LNCB94 ->

### ITEM rule_induction-1-9
A legacy system transforms product codes with a fixed hidden rule. Examples:
MLEH62 -> H62MLE
PFDD42 -> D42PFD
SBQM91 -> M91SBQ
XMYG35 -> G35XMY
TBZL54 -> L54TBZ
KWQJ41 -> J41KWQ

Apply the same rule:
KDIU06 ->

### ITEM rule_induction-1-10
A legacy system transforms product codes with a fixed hidden rule. Examples:
OKTA25 -> A25OKT
TRUS72 -> S72TRU
JXVJ87 -> J87JXV
BKIQ63 -> Q63BKI
NMGT64 -> T64NMG
BJAB78 -> B78BJA

Apply the same rule:
JPDW86 ->

### ITEM rule_induction-1-11
A legacy system transforms product codes with a fixed hidden rule. Examples:
BNXD82 -> COYE82
GHIB98 -> HIJC98
EURO26 -> FVSP26
PKIN80 -> QLJO80
ANXF13 -> BOYG13
KAZU22 -> LBAV22

Apply the same rule:
MAHU69 ->

### ITEM rule_induction-1-12
A legacy system transforms product codes with a fixed hidden rule. Examples:
KDZF27 -> F27KDZ
KZTO16 -> O16KZT
NWPC09 -> C09NWP
CXTZ10 -> Z10CXT
WJRN68 -> N68WJR
ZNLT98 -> T98ZNL

Apply the same rule:
EVCP58 ->

### ITEM rule_induction-1-13
A legacy system transforms product codes with a fixed hidden rule. Examples:
ERSV89 -> FSTW89
LVEV39 -> MWFW39
AQCS96 -> BRDT96
CETV56 -> DFUW56
LCWC75 -> MDXD75
ZVEY47 -> AWFZ47

Apply the same rule:
FPBU16 ->

### ITEM rule_induction-1-14
A legacy system transforms product codes with a fixed hidden rule. Examples:
UHWE76 -> UUHWE76
TVDM46 -> TTVDM46
UNQK50 -> UUNQK50
GSHB56 -> GGSHB56
CMMV33 -> CCMMV33
QHTI36 -> QQHTI36

Apply the same rule:
ZKMI58 ->

### ITEM rule_induction-1-15
A legacy system transforms product codes with a fixed hidden rule. Examples:
KXMF45 -> 54FMXK
URBE35 -> 53EBRU
VKHA59 -> 95AHKV
OATC71 -> 17CTAO
QHLE09 -> 90ELHQ
SPLI66 -> 66ILPS

Apply the same rule:
KABF15 ->

### ITEM rule_induction-1-16
A legacy system transforms product codes with a fixed hidden rule. Examples:
SXEF02 -> SXEF
PNOO32 -> PNOO
RGMZ92 -> RGMZ
MBKG67 -> MBKG
RLSZ51 -> RLSZ
GJNI55 -> GJNI

Apply the same rule:
RAJT24 ->

### ITEM rule_induction-1-17
A legacy system transforms product codes with a fixed hidden rule. Examples:
TBRV85 -> TBRV
WCOG75 -> WCOG
LIJI56 -> LIJI
PGBE97 -> PGBE
LSHO13 -> LSHO
NZOQ94 -> NZOQ

Apply the same rule:
PLQA51 ->

### ITEM rule_induction-1-18
A legacy system transforms product codes with a fixed hidden rule. Examples:
BYSU13 -> U13BYS
DPYP26 -> P26DPY
VEHB72 -> B72VEH
WCLX20 -> X20WCL
JGJA43 -> A43JGJ
UMUB51 -> B51UMU

Apply the same rule:
XDDL09 ->

### ITEM rule_induction-1-19
A legacy system transforms product codes with a fixed hidden rule. Examples:
ZOLD14 -> ZZOLD14
LCOG62 -> LLCOG62
RTKT56 -> RRTKT56
VAJZ46 -> VVAJZ46
TCSB87 -> TTCSB87
NBIN99 -> NNBIN99

Apply the same rule:
WMXZ01 ->

### ITEM rule_induction-2-0
A legacy system transforms product codes with a fixed hidden rule. Examples:
FEDN98 -> DN98FFE
CKLI11 -> LI11CCK
ZULI74 -> LI74ZZU
ZODP04 -> DP04ZZO
RBHQ68 -> HQ68RRB
NKKL92 -> KL92NNK

Apply the same rule:
BRNI28 ->

### ITEM rule_induction-2-1
A legacy system transforms product codes with a fixed hidden rule. Examples:
KDON98 -> KKDON
PVUW46 -> PPVUW
LATL49 -> LLATL
FASA96 -> FFASA
HTKC91 -> HHTKC
LXSA52 -> LLXSA

Apply the same rule:
DVKP95 ->

### ITEM rule_induction-2-2
A legacy system transforms product codes with a fixed hidden rule. Examples:
MUAZ08 -> NNVBA08
QJXN37 -> RRKYO37
QABH93 -> RRBCI93
MIQF07 -> NNJRG07
FMCP46 -> GGNDQ46
GBVH33 -> HHCWI33

Apply the same rule:
QVUP23 ->

### ITEM rule_induction-2-3
A legacy system transforms product codes with a fixed hidden rule. Examples:
TGDJ33 -> UUHEK33
QDNY88 -> RREOZ88
VPWN66 -> WWQXO66
PDPH89 -> QQEQI89
VWDR97 -> WWXES97
OXVQ08 -> PPYWR08

Apply the same rule:
HFOR23 ->

### ITEM rule_induction-2-4
A legacy system transforms product codes with a fixed hidden rule. Examples:
PNOR77 -> ORPN
XGFF17 -> FFXG
VVGJ91 -> GJVV
KFMH51 -> MHKF
ZDXF64 -> XFZD
JGWK03 -> WKJG

Apply the same rule:
MLEC47 ->

### ITEM rule_induction-2-5
A legacy system transforms product codes with a fixed hidden rule. Examples:
AUWX22 -> Y22BVX
DQQD75 -> E75ERR
QLGY12 -> Z12RMH
KFRN13 -> O13LGS
NJOE41 -> F41OKP
NNEP40 -> Q40OOF

Apply the same rule:
CTQX55 ->

### ITEM rule_induction-2-6
A legacy system transforms product codes with a fixed hidden rule. Examples:
GCKL32 -> HHDLM32
JRZG11 -> KKSAH11
XASQ79 -> YYBTR79
ILVN66 -> JJMWO66
WLYD07 -> XXMZE07
BXDS60 -> CCYET60

Apply the same rule:
UJLD51 ->

### ITEM rule_induction-2-7
A legacy system transforms product codes with a fixed hidden rule. Examples:
LHQM26 -> MQHL
MGID18 -> DIGM
SALQ04 -> QLAS
PAYY74 -> YYAP
YVZS30 -> SZVY
NRAX85 -> XARN

Apply the same rule:
PISP01 ->

### ITEM rule_induction-2-8
A legacy system transforms product codes with a fixed hidden rule. Examples:
CPEH81 -> HH81CPE
NVMX37 -> XX37NVM
TNDB54 -> BB54TND
QWJH98 -> HH98QWJ
CPJY96 -> YY96CPJ
CCIG93 -> GG93CCI

Apply the same rule:
JDMJ56 ->

### ITEM rule_induction-2-9
A legacy system transforms product codes with a fixed hidden rule. Examples:
HVMX99 -> Y99IWN
VUHE76 -> F76WVI
KEJV35 -> W35LFK
BFYV44 -> W44CGZ
AAHB65 -> C65BBI
SYIT08 -> U08TZJ

Apply the same rule:
QIEN36 ->

### ITEM rule_induction-2-10
A legacy system transforms product codes with a fixed hidden rule. Examples:
JOCZ08 -> 880ZCOJ
TYWP47 -> 774PWYT
OCDY05 -> 550YDCO
PQBH03 -> 330HBQP
KCLM40 -> 004MLCK
PNWW14 -> 441WWNP

Apply the same rule:
AFNK12 ->

### ITEM rule_induction-2-11
A legacy system transforms product codes with a fixed hidden rule. Examples:
ODKQ66 -> 66RLEP
MVZX15 -> 51YAWN
FRMW20 -> 02XNSG
WIKU10 -> 01VLJX
RAFE00 -> 00FGBS
NVHF38 -> 83GIWO

Apply the same rule:
NCWC44 ->

### ITEM rule_induction-2-12
A legacy system transforms product codes with a fixed hidden rule. Examples:
RXZE42 -> SSYAF42
MDUH14 -> NNEVI14
LMTR02 -> MMNUS02
XBMD93 -> YYCNE93
WZMI62 -> XXANJ62
SGHD66 -> TTHIE66

Apply the same rule:
AUKU37 ->

### ITEM rule_induction-2-13
A legacy system transforms product codes with a fixed hidden rule. Examples:
RZZF86 -> SSAAG86
WAXA06 -> XXBYB06
LEAA91 -> MMFBB91
RDNR48 -> SSEOS48
LBMT59 -> MMCNU59
XMSJ30 -> YYNTK30

Apply the same rule:
EFTX82 ->

### ITEM rule_induction-2-14
A legacy system transforms product codes with a fixed hidden rule. Examples:
UYBP24 -> VVZCQ24
HMDA00 -> IINEB00
LJFP25 -> MMKGQ25
LMKK23 -> MMNLL23
SAEV14 -> TTBFW14
BHOK72 -> CCIPL72

Apply the same rule:
AKZH26 ->

