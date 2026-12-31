import Hakata
/-! Written by code/build_lean.py from pool/pool.json. Do not edit. -/
namespace Hakata

def month1 : List Question := [
  ⟨1, "Carbon dioxide in the air at Mauna Loa, average for January 2027", "", " parts per million", 2, [43012, 43042, 43063, 43080, 43095, 43108, 43121, 43133, 43145, 43158, 43171, 43186, 43203, 43224, 43254]⟩,
  ⟨2, "How much warmer the whole Earth was in January 2027 than the 1951 to 1980 average", "", " degrees C", 2, [147, 153, 158, 161, 164, 167, 170, 172, 175, 177, 180, 183, 187, 191, 197]⟩,
  ⟨3, "Area of the Arctic Ocean covered by sea ice, average for January 2027", "", " million square kilometres", 2, [1308, 1318, 1326, 1331, 1336, 1341, 1346, 1350, 1354, 1359, 1363, 1369, 1374, 1382, 1392]⟩,
  ⟨4, "Area of sea ice around Antarctica, average for January 2027", "", " million square kilometres", 2, [308, 342, 365, 384, 401, 416, 430, 444, 458, 472, 487, 503, 522, 545, 579]⟩,
  ⟨5, "Earthquakes of magnitude 5 or more, worldwide, in January 2027", "", " earthquakes", 0, [119, 129, 137, 144, 150, 156, 161, 167, 173, 179, 186, 194, 204, 216, 235]⟩,
  ⟨6, "Mean number of sunspots in January 2027", "", " sunspots", 1, [357, 401, 435, 464, 491, 517, 543, 569, 597, 627, 661, 699, 746, 809, 909]⟩,
  ⟨7, "World food prices in January 2027: the FAO Food Price Index", "", " points", 1, [1228, 1250, 1266, 1279, 1290, 1300, 1310, 1320, 1330, 1340, 1351, 1363, 1376, 1394, 1419]⟩,
  ⟨8, "World price of wheat, average for January 2027", "US$", " a tonne", 1, [1667, 1736, 1786, 1827, 1863, 1897, 1930, 1963, 1996, 2031, 2068, 2109, 2158, 2219, 2312]⟩,
  ⟨9, "How much ten large newspapers wrote of war and the threat of war in January 2027: the Geopolitical Risk Index", "", " points", 2, [10097, 11139, 11916, 12583, 13196, 13784, 14365, 14956, 15570, 16227, 16950, 17775, 18770, 20079, 22153]⟩,
  ⟨10, "How unsure the world was about economic policy in January 2027: the Global Economic Policy Uncertainty Index, current prices", "", " points", 1, [2188, 2384, 2528, 2651, 2763, 2870, 2975, 3081, 3191, 3308, 3436, 3581, 3755, 3982, 4338]⟩,
  ⟨11, "Rockets launched towards orbit, worldwide, in January 2027, failures included", "", " launches", 0, [19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 34]⟩,
  ⟨12, "What TSMC, maker of most of the world's advanced chips, sold in January 2027", "", " million Taiwan dollars", 0, [443379, 465398, 481127, 494224, 505952, 516941, 527581, 538168, 548966, 560266, 572434, 586019, 601970, 622316, 653221]⟩,
  ⟨13, "New papers sent to arXiv in January 2027", "", " papers", 0, [24035, 24957, 25609, 26149, 26630, 27078, 27510, 27938, 28372, 28824, 29309, 29848, 30477, 31274, 32474]⟩,
  ⟨14, "How much US consumer prices rose over the twelve months to January 2027", "", " per cent", 2, [250, 281, 302, 319, 334, 347, 360, 373, 386, 399, 412, 427, 444, 465, 496]⟩,
  ⟨15, "What the US government paid to borrow for ten years, average for January 2027", "", " per cent", 2, [447, 459, 468, 475, 481, 487, 492, 497, 502, 507, 513, 519, 526, 535, 547]⟩,
  ⟨16, "Last published level of Lake Kariba in January 2027", "", " metres above the sea", 2, [47801, 47818, 47830, 47840, 47848, 47856, 47863, 47870, 47877, 47884, 47892, 47900, 47910, 47922, 47939]⟩,
  ⟨17, "Price of Brent crude oil, average for January 2027", "US$", " a barrel", 2, [7624, 8069, 8390, 8658, 8899, 9126, 9346, 9566, 9791, 10028, 10283, 10569, 10907, 11340, 12002]⟩,
  ⟨18, "Price of one bitcoin, average of the daily prices in January 2027", "US$", "", 0, [38893, 41061, 42618, 43918, 45087, 46184, 47249, 48312, 49398, 50538, 51768, 53145, 54767, 56843, 60012]⟩,
  ⟨19, "Volume of world trade in goods in January 2027", "", " points", 1, [1189, 1198, 1204, 1209, 1213, 1217, 1221, 1225, 1229, 1233, 1237, 1241, 1246, 1253, 1262]⟩,
  ⟨20, "Asteroids that passed closer to Earth than the Moon in January 2027", "", " asteroids", 0, [5, 7, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 22]⟩,
  ⟨21, "Price of natural gas at Henry Hub, average for January 2027", "US$", " a million BTU", 2, [188, 212, 230, 246, 260, 274, 289, 303, 318, 335, 353, 374, 399, 434, 489]⟩,
  ⟨22, "World price of copper, average for January 2027", "US$", " a tonne", 0, [11740, 12069, 12300, 12489, 12657, 12813, 12962, 13110, 13259, 13414, 13579, 13762, 13974, 14241, 14640]⟩,
  ⟨23, "New articles started on the English Wikipedia in January 2027", "", " articles", 0, [14818, 15211, 15487, 15714, 15914, 16100, 16279, 16454, 16632, 16816, 17013, 17230, 17482, 17799, 18271]⟩,
  ⟨24, "World price of rice, average for January 2027", "US$", " a tonne", 1, [3880, 4001, 4086, 4156, 4217, 4275, 4330, 4385, 4440, 4498, 4559, 4627, 4706, 4806, 4955]⟩,
  ⟨25, "How nervous Wall Street was in January 2027: average of the daily VIX closes", "", " index points", 2, [1409, 1510, 1584, 1645, 1701, 1754, 1806, 1858, 1912, 1968, 2029, 2098, 2180, 2286, 2450]⟩]
theorem month1_rises : ∀ q ∈ month1, q.cuts.length = 15 ∧ Rising q.cuts := by decide

def month2 : List Question := [
  ⟨26, "Carbon dioxide in the air at Mauna Loa, average for February 2027", "", " parts per million", 2, [43085, 43115, 43136, 43153, 43168, 43181, 43194, 43206, 43218, 43231, 43244, 43259, 43276, 43297, 43327]⟩,
  ⟨27, "How much warmer the whole Earth was in February 2027 than the 1951 to 1980 average", "", " degrees C", 2, [140, 148, 153, 158, 162, 165, 169, 172, 175, 178, 182, 186, 190, 196, 204]⟩,
  ⟨28, "Area of the Arctic Ocean covered by sea ice, average for February 2027", "", " million square kilometres", 2, [1391, 1402, 1409, 1415, 1420, 1425, 1429, 1434, 1438, 1443, 1447, 1452, 1458, 1466, 1476]⟩,
  ⟨29, "Area of sea ice around Antarctica, average for February 2027", "", " million square kilometres", 2, [183, 202, 215, 226, 235, 244, 252, 260, 268, 276, 284, 294, 304, 318, 337]⟩,
  ⟨30, "Earthquakes of magnitude 5 or more, worldwide, in February 2027", "", " earthquakes", 0, [119, 129, 137, 144, 150, 156, 161, 167, 173, 179, 186, 194, 204, 216, 235]⟩,
  ⟨31, "Mean number of sunspots in February 2027", "", " sunspots", 1, [341, 388, 423, 455, 484, 512, 540, 569, 600, 633, 670, 713, 766, 836, 950]⟩,
  ⟨32, "World food prices in February 2027: the FAO Food Price Index", "", " points", 1, [1195, 1225, 1246, 1263, 1279, 1293, 1307, 1320, 1334, 1348, 1363, 1379, 1398, 1422, 1458]⟩,
  ⟨33, "World price of wheat, average for February 2027", "US$", " a tonne", 1, [1606, 1689, 1748, 1797, 1841, 1883, 1923, 1963, 2004, 2047, 2093, 2144, 2205, 2282, 2400]⟩,
  ⟨34, "How much ten large newspapers wrote of war and the threat of war in February 2027: the Geopolitical Risk Index", "", " points", 2, [9723, 10829, 11659, 12376, 13038, 13676, 14310, 14956, 15631, 16355, 17154, 18072, 19184, 20654, 23003]⟩,
  ⟨35, "How unsure the world was about economic policy in February 2027: the Global Economic Policy Uncertainty Index, current prices", "", " points", 1, [2095, 2307, 2465, 2600, 2725, 2844, 2962, 3081, 3205, 3338, 3484, 3650, 3851, 4114, 4531]⟩,
  ⟨36, "Rockets launched towards orbit, worldwide, in February 2027, failures included", "", " launches", 0, [19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 34]⟩,
  ⟨37, "What TSMC, maker of most of the world's advanced chips, sold in February 2027", "", " million Taiwan dollars", 0, [351005, 368436, 380889, 391257, 400541, 409241, 417664, 426045, 434594, 443539, 453173, 463927, 476555, 492662, 517128]⟩,
  ⟨38, "New papers sent to arXiv in February 2027", "", " papers", 0, [25071, 26033, 26714, 27277, 27778, 28245, 28696, 29142, 29595, 30067, 30573, 31135, 31791, 32623, 33874]⟩,
  ⟨39, "How much US consumer prices rose over the twelve months to February 2027", "", " per cent", 2, [212, 252, 280, 302, 322, 339, 356, 373, 390, 407, 424, 444, 466, 494, 534]⟩,
  ⟨40, "What the US government paid to borrow for ten years, average for February 2027", "", " per cent", 2, [434, 450, 460, 469, 477, 484, 491, 497, 503, 510, 517, 525, 534, 544, 560]⟩,
  ⟨41, "Last published level of Lake Kariba in February 2027", "", " metres above the sea", 2, [47803, 47829, 47848, 47863, 47876, 47888, 47899, 47910, 47921, 47932, 47944, 47957, 47972, 47991, 48017]⟩,
  ⟨42, "Price of Brent crude oil, average for February 2027", "US$", " a barrel", 2, [7325, 7831, 8198, 8507, 8786, 9050, 9308, 9566, 9831, 10111, 10415, 10757, 11163, 11686, 12492]⟩,
  ⟨43, "Price of one bitcoin, average of the daily prices in February 2027", "US$", "", 0, [34011, 37133, 39437, 41404, 43201, 44915, 46604, 48312, 50082, 51965, 54028, 56373, 59184, 62857, 68626]⟩,
  ⟨44, "Volume of world trade in goods in February 2027", "", " points", 1, [1186, 1196, 1202, 1208, 1213, 1217, 1221, 1225, 1229, 1233, 1238, 1242, 1248, 1255, 1265]⟩,
  ⟨45, "Asteroids that passed closer to Earth than the Moon in February 2027", "", " asteroids", 0, [5, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 21, 23]⟩,
  ⟨46, "Smallest area of sea ice around Antarctica on any day this summer", "", " million square kilometres", 2, [174, 184, 191, 197, 202, 206, 211, 215, 219, 224, 228, 233, 239, 246, 256]⟩,
  ⟨47, "Living languages in the world, as counted in the 2027 edition of Ethnologue", "", " languages", 0, [7157, 7160, 7162, 7164, 7165, 7166, 7168, 7169, 7170, 7172, 7173, 7174, 7176, 7178, 7181]⟩,
  ⟨48, "South African rand to one US dollar, average for February 2027", "", " rand", 2, [1590, 1617, 1635, 1650, 1664, 1676, 1688, 1699, 1711, 1722, 1735, 1749, 1765, 1785, 1815]⟩,
  ⟨49, "Height of Lake Mead behind Hoover Dam at the end of February 2027", "", " feet above the sea", 2, [104377, 104514, 104608, 104683, 104749, 104810, 104867, 104923, 104979, 105037, 105097, 105164, 105239, 105333, 105470]⟩,
  ⟨50, "World price of all raw materials together, average for February 2027", "", " points", 2, [18110, 18760, 19219, 19598, 19935, 20249, 20552, 20851, 21155, 21470, 21809, 22184, 22622, 23176, 24007]⟩]
theorem month2_rises : ∀ q ∈ month2, q.cuts.length = 15 ∧ Rising q.cuts := by decide

def month3 : List Question := [
  ⟨51, "Carbon dioxide in the air at Mauna Loa, average for March 2027", "", " parts per million", 2, [43165, 43195, 43216, 43233, 43248, 43261, 43274, 43286, 43298, 43311, 43324, 43339, 43356, 43377, 43407]⟩,
  ⟨52, "How much warmer the whole Earth was in March 2027 than the 1951 to 1980 average", "", " degrees C", 2, [154, 161, 166, 170, 173, 176, 179, 182, 185, 188, 192, 195, 199, 204, 211]⟩,
  ⟨53, "Area of the Arctic Ocean covered by sea ice, average for March 2027", "", " million square kilometres", 2, [1408, 1420, 1428, 1435, 1441, 1446, 1451, 1456, 1461, 1466, 1472, 1478, 1484, 1493, 1505]⟩,
  ⟨54, "Area of sea ice around Antarctica, average for March 2027", "", " million square kilometres", 2, [244, 271, 290, 305, 319, 331, 342, 353, 365, 376, 388, 401, 417, 435, 463]⟩,
  ⟨55, "Earthquakes of magnitude 5 or more, worldwide, in March 2027", "", " earthquakes", 0, [119, 129, 137, 144, 150, 156, 161, 167, 173, 179, 186, 194, 204, 216, 235]⟩,
  ⟨56, "Mean number of sunspots in March 2027", "", " sunspots", 1, [313, 364, 403, 438, 471, 503, 536, 569, 605, 645, 689, 740, 804, 891, 1035]⟩,
  ⟨57, "World food prices in March 2027: the FAO Food Price Index", "", " points", 1, [1166, 1203, 1229, 1250, 1269, 1286, 1303, 1320, 1337, 1354, 1373, 1394, 1418, 1449, 1494]⟩,
  ⟨58, "World price of wheat, average for March 2027", "US$", " a tonne", 1, [1559, 1652, 1718, 1774, 1824, 1871, 1917, 1963, 2010, 2059, 2112, 2172, 2243, 2333, 2471]⟩,
  ⟨59, "How much ten large newspapers wrote of war and the threat of war in March 2027: the Geopolitical Risk Index", "", " points", 2, [9407, 10564, 11438, 12198, 12902, 13583, 14261, 14956, 15684, 16467, 17336, 18337, 19554, 21173, 23776]⟩,
  ⟨60, "How unsure the world was about economic policy in March 2027: the Global Economic Policy Uncertainty Index, current prices", "", " points", 1, [2074, 2290, 2451, 2589, 2716, 2838, 2958, 3081, 3209, 3345, 3495, 3667, 3873, 4146, 4577]⟩,
  ⟨61, "Rockets launched towards orbit, worldwide, in March 2027, failures included", "", " launches", 0, [19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 34]⟩,
  ⟨62, "What TSMC, maker of most of the world's advanced chips, sold in March 2027", "", " million Taiwan dollars", 0, [458778, 481561, 497837, 511389, 523525, 534895, 545905, 556859, 568032, 579724, 592316, 606372, 622878, 643930, 675908]⟩,
  ⟨63, "New papers sent to arXiv in March 2027", "", " papers", 0, [31011, 32201, 33043, 33739, 34359, 34938, 35495, 36047, 36607, 37191, 37817, 38512, 39323, 40352, 41900]⟩,
  ⟨64, "How much US consumer prices rose over the twelve months to March 2027", "", " per cent", 2, [181, 229, 262, 289, 312, 333, 353, 373, 393, 413, 434, 457, 484, 517, 565]⟩,
  ⟨65, "What the US government paid to borrow for ten years, average for March 2027", "", " per cent", 2, [423, 441, 454, 464, 473, 482, 489, 497, 505, 512, 521, 530, 540, 553, 571]⟩,
  ⟨66, "Last published level of Lake Kariba in March 2027", "", " metres above the sea", 2, [47804, 47841, 47866, 47886, 47904, 47920, 47935, 47950, 47965, 47980, 47996, 48014, 48034, 48059, 48096]⟩,
  ⟨67, "Price of Brent crude oil, average for March 2027", "US$", " a barrel", 2, [7196, 7727, 8114, 8441, 8737, 9017, 9291, 9566, 9849, 10149, 10474, 10841, 11278, 11842, 12716]⟩,
  ⟨68, "Price of one bitcoin, average of the daily prices in March 2027", "US$", "", 0, [31414, 34985, 37667, 39982, 42121, 44180, 46226, 48312, 50492, 52830, 55413, 58377, 61966, 66715, 74299]⟩,
  ⟨69, "Volume of world trade in goods in March 2027", "", " points", 1, [1182, 1193, 1200, 1206, 1211, 1216, 1221, 1225, 1230, 1234, 1239, 1244, 1251, 1258, 1270]⟩,
  ⟨70, "Asteroids that passed closer to Earth than the Moon in March 2027", "", " asteroids", 0, [7, 9, 11, 12, 13, 15, 16, 17, 18, 19, 20, 21, 22, 24, 26]⟩,
  ⟨71, "Largest area of Arctic sea ice on any day this winter", "", " million square kilometres", 2, [1398, 1406, 1411, 1416, 1420, 1423, 1427, 1430, 1433, 1437, 1440, 1444, 1449, 1454, 1462]⟩,
  ⟨72, "Power stations run on sun, wind, water and other renewables that the world added in 2026", "", " gigawatts", 0, [638, 661, 677, 690, 701, 711, 721, 730, 739, 749, 759, 770, 783, 799, 822]⟩,
  ⟨73, "Japanese yen to one US dollar, average for March 2027", "", " yen", 1, [1455, 1488, 1510, 1529, 1546, 1561, 1576, 1590, 1605, 1620, 1636, 1653, 1674, 1699, 1738]⟩,
  ⟨74, "New biology papers posted on bioRxiv in March 2027", "", " papers", 0, [4965, 5061, 5128, 5182, 5231, 5275, 5318, 5359, 5402, 5445, 5491, 5542, 5601, 5675, 5785]⟩,
  ⟨75, "World price of maize, average for March 2027", "US$", " a tonne", 1, [1717, 1806, 1870, 1924, 1971, 2016, 2060, 2103, 2147, 2193, 2243, 2299, 2365, 2448, 2576]⟩]
theorem month3_rises : ∀ q ∈ month3, q.cuts.length = 15 ∧ Rising q.cuts := by decide

def month4 : List Question := [
  ⟨76, "Carbon dioxide in the air at Mauna Loa, average for April 2027", "", " parts per million", 2, [43262, 43292, 43313, 43330, 43345, 43358, 43371, 43383, 43395, 43408, 43421, 43436, 43453, 43474, 43504]⟩,
  ⟨77, "How much warmer the whole Earth was in April 2027 than the 1951 to 1980 average", "", " degrees C", 2, [151, 157, 160, 163, 166, 168, 170, 173, 175, 177, 179, 182, 185, 189, 194]⟩,
  ⟨78, "Area of the Arctic Ocean covered by sea ice, average for April 2027", "", " million square kilometres", 2, [1342, 1353, 1361, 1368, 1373, 1379, 1383, 1388, 1393, 1398, 1403, 1409, 1415, 1423, 1435]⟩,
  ⟨79, "Area of sea ice around Antarctica, average for April 2027", "", " million square kilometres", 2, [510, 542, 564, 582, 598, 612, 626, 639, 652, 666, 680, 695, 713, 735, 768]⟩,
  ⟨80, "Earthquakes of magnitude 5 or more, worldwide, in April 2027", "", " earthquakes", 0, [119, 129, 137, 144, 150, 156, 161, 167, 173, 179, 186, 194, 204, 216, 235]⟩,
  ⟨81, "Mean number of sunspots in April 2027", "", " sunspots", 1, [299, 352, 393, 429, 464, 498, 533, 569, 608, 651, 699, 755, 826, 922, 1083]⟩,
  ⟨82, "World food prices in April 2027: the FAO Food Price Index", "", " points", 1, [1140, 1183, 1213, 1238, 1260, 1281, 1300, 1320, 1340, 1361, 1383, 1408, 1436, 1473, 1528]⟩,
  ⟨83, "World price of wheat, average for April 2027", "US$", " a tonne", 1, [1513, 1615, 1689, 1751, 1807, 1860, 1911, 1963, 2016, 2072, 2133, 2201, 2282, 2386, 2546]⟩,
  ⟨84, "How much ten large newspapers wrote of war and the threat of war in April 2027: the Geopolitical Risk Index", "", " points", 2, [9193, 10383, 11287, 12075, 12808, 13518, 14228, 14956, 15721, 16546, 17464, 18523, 19816, 21541, 24330]⟩,
  ⟨85, "How unsure the world was about economic policy in April 2027: the Global Economic Policy Uncertainty Index, current prices", "", " points", 1, [1999, 2227, 2399, 2547, 2684, 2816, 2947, 3081, 3221, 3371, 3536, 3727, 3957, 4262, 4749]⟩,
  ⟨86, "Rockets launched towards orbit, worldwide, in April 2027, failures included", "", " launches", 0, [19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 34]⟩,
  ⟨87, "What TSMC, maker of most of the world's advanced chips, sold in April 2027", "", " million Taiwan dollars", 0, [453844, 476382, 492484, 505889, 517894, 529143, 540034, 550870, 561924, 573490, 585946, 599851, 616179, 637005, 668639]⟩,
  ⟨88, "New papers sent to arXiv in April 2027", "", " papers", 0, [29104, 30220, 31011, 31664, 32246, 32789, 33312, 33830, 34356, 34903, 35491, 36143, 36905, 37870, 39322]⟩,
  ⟨89, "How much US consumer prices rose over the twelve months to April 2027", "", " per cent", 2, [155, 210, 247, 277, 304, 328, 351, 373, 395, 418, 442, 469, 499, 536, 591]⟩,
  ⟨90, "What the US government paid to borrow for ten years, average for April 2027", "", " per cent", 2, [413, 434, 449, 460, 470, 480, 488, 497, 506, 514, 524, 534, 545, 560, 581]⟩,
  ⟨91, "Last published level of Lake Kariba in April 2027", "", " metres above the sea", 2, [47843, 47895, 47930, 47959, 47984, 48007, 48029, 48050, 48071, 48093, 48116, 48141, 48170, 48205, 48257]⟩,
  ⟨92, "Price of Brent crude oil, average for April 2027", "US$", " a barrel", 2, [7116, 7663, 8062, 8399, 8706, 8996, 9280, 9566, 9861, 10172, 10511, 10895, 11351, 11942, 12859]⟩,
  ⟨93, "Price of one bitcoin, average of the daily prices in April 2027", "US$", "", 0, [29808, 33635, 36541, 39070, 41422, 43701, 45978, 48312, 50765, 53409, 56347, 59740, 63875, 69393, 78303]⟩,
  ⟨94, "Volume of world trade in goods in April 2027", "", " points", 1, [1178, 1190, 1198, 1204, 1210, 1215, 1220, 1225, 1230, 1235, 1240, 1246, 1253, 1261, 1274]⟩,
  ⟨95, "Asteroids that passed closer to Earth than the Moon in April 2027", "", " asteroids", 0, [6, 9, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 22, 23, 26]⟩,
  ⟨96, "What the world spent on its armed forces in 2026", "US$", " billion", 0, [2900, 2932, 2955, 2973, 2988, 3003, 3017, 3030, 3043, 3057, 3072, 3087, 3105, 3128, 3160]⟩,
  ⟨97, "How much the IMF expects the world economy to grow in 2027, in its April 2027 outlook", "", " per cent", 1, [26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40]⟩,
  ⟨98, "People worth a billion US dollars or more, on the Forbes list of 2027", "", " people", 0, [3409, 3481, 3531, 3572, 3607, 3639, 3670, 3700, 3730, 3761, 3793, 3828, 3869, 3919, 3991]⟩,
  ⟨99, "How confident American shoppers feel, final index for April 2027", "", " index points", 1, [461, 485, 502, 516, 529, 541, 553, 564, 576, 588, 601, 616, 633, 656, 689]⟩,
  ⟨100, "Price of natural gas at Henry Hub, average for April 2027", "US$", " a million BTU", 2, [149, 178, 201, 222, 242, 261, 282, 303, 326, 351, 380, 414, 457, 516, 617]⟩]
theorem month4_rises : ∀ q ∈ month4, q.cuts.length = 15 ∧ Rising q.cuts := by decide

def month5 : List Question := [
  ⟨101, "Carbon dioxide in the air at Mauna Loa, average for May 2027", "", " parts per million", 2, [43384, 43414, 43435, 43452, 43467, 43480, 43493, 43505, 43517, 43530, 43543, 43558, 43575, 43596, 43626]⟩,
  ⟨102, "How much warmer the whole Earth was in May 2027 than the 1951 to 1980 average", "", " degrees C", 2, [146, 152, 155, 158, 161, 163, 166, 168, 170, 172, 175, 177, 180, 184, 190]⟩,
  ⟨103, "Area of the Arctic Ocean covered by sea ice, average for May 2027", "", " million square kilometres", 2, [1204, 1217, 1226, 1233, 1239, 1244, 1250, 1255, 1260, 1265, 1271, 1277, 1284, 1293, 1306]⟩,
  ⟨104, "Area of sea ice around Antarctica, average for May 2027", "", " million square kilometres", 2, [828, 861, 883, 902, 917, 932, 946, 959, 973, 986, 1001, 1017, 1035, 1058, 1090]⟩,
  ⟨105, "Earthquakes of magnitude 5 or more, worldwide, in May 2027", "", " earthquakes", 0, [119, 129, 137, 144, 150, 156, 161, 167, 173, 179, 186, 194, 204, 216, 235]⟩,
  ⟨106, "Mean number of sunspots in May 2027", "", " sunspots", 1, [284, 338, 381, 419, 456, 493, 530, 569, 612, 658, 711, 773, 851, 959, 1142]⟩,
  ⟨107, "World food prices in May 2027: the FAO Food Price Index", "", " points", 1, [1117, 1165, 1199, 1227, 1252, 1275, 1298, 1320, 1343, 1367, 1392, 1420, 1454, 1496, 1560]⟩,
  ⟨108, "World price of wheat, average for May 2027", "US$", " a tonne", 1, [1466, 1577, 1658, 1727, 1789, 1848, 1905, 1963, 2023, 2086, 2154, 2232, 2324, 2443, 2628]⟩,
  ⟨109, "How much ten large newspapers wrote of war and the threat of war in May 2027: the Geopolitical Risk Index", "", " points", 2, [9201, 10390, 11293, 12080, 12811, 13520, 14229, 14956, 15719, 16543, 17459, 18516, 19806, 21527, 24309]⟩,
  ⟨110, "How unsure the world was about economic policy in May 2027: the Global Economic Policy Uncertainty Index, current prices", "", " points", 1, [1971, 2204, 2380, 2532, 2672, 2808, 2943, 3081, 3225, 3380, 3552, 3749, 3989, 4306, 4815]⟩,
  ⟨111, "Rockets launched towards orbit, worldwide, in May 2027, failures included", "", " launches", 0, [19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 34]⟩,
  ⟨112, "What TSMC, maker of most of the world's advanced chips, sold in May 2027", "", " million Taiwan dollars", 0, [460749, 483630, 499976, 513586, 525774, 537193, 548251, 559252, 570473, 582215, 594861, 608977, 625554, 646697, 678812]⟩,
  ⟨113, "New papers sent to arXiv in May 2027", "", " papers", 0, [32621, 33872, 34757, 35490, 36142, 36750, 37337, 37917, 38507, 39121, 39779, 40510, 41364, 42446, 44074]⟩,
  ⟨114, "How much US consumer prices rose over the twelve months to May 2027", "", " per cent", 2, [133, 193, 234, 268, 297, 323, 348, 373, 398, 423, 449, 478, 512, 553, 613]⟩,
  ⟨115, "What the US government paid to borrow for ten years, average for May 2027", "", " per cent", 2, [406, 429, 444, 457, 468, 478, 488, 497, 506, 516, 526, 537, 550, 565, 588]⟩,
  ⟨116, "Last published level of Lake Kariba in May 2027", "", " metres above the sea", 2, [47869, 47934, 47979, 48015, 48047, 48076, 48103, 48130, 48157, 48184, 48213, 48245, 48281, 48326, 48391]⟩,
  ⟨117, "Price of Brent crude oil, average for May 2027", "US$", " a barrel", 2, [6952, 7530, 7954, 8313, 8641, 8952, 9258, 9566, 9884, 10222, 10590, 11007, 11505, 12153, 13163]⟩,
  ⟨118, "Price of one bitcoin, average of the daily prices in May 2027", "US$", "", 0, [28335, 32381, 35485, 38209, 40759, 43244, 45740, 48312, 51029, 53974, 57265, 61086, 65775, 72081, 82374]⟩,
  ⟨119, "Volume of world trade in goods in May 2027", "", " points", 1, [1174, 1187, 1195, 1202, 1209, 1214, 1220, 1225, 1230, 1236, 1242, 1248, 1255, 1264, 1278]⟩,
  ⟨120, "Asteroids that passed closer to Earth than the Moon in May 2027", "", " asteroids", 0, [7, 10, 11, 13, 14, 15, 16, 17, 18, 19, 20, 22, 23, 25, 27]⟩,
  ⟨121, "World price of copper, average for May 2027", "US$", " a tonne", 0, [10756, 11302, 11692, 12018, 12309, 12582, 12847, 13110, 13379, 13660, 13963, 14302, 14700, 15207, 15979]⟩,
  ⟨122, "New articles started on the English Wikipedia in May 2027", "", " articles", 0, [14818, 15211, 15487, 15714, 15914, 16100, 16279, 16454, 16632, 16816, 17013, 17230, 17482, 17799, 18271]⟩,
  ⟨123, "World price of rice, average for May 2027", "US$", " a tonne", 1, [3435, 3651, 3808, 3939, 4057, 4168, 4277, 4385, 4496, 4613, 4740, 4882, 5050, 5266, 5598]⟩,
  ⟨124, "How nervous Wall Street was in May 2027: average of the daily VIX closes", "", " index points", 2, [1409, 1510, 1584, 1645, 1701, 1754, 1806, 1858, 1912, 1968, 2029, 2098, 2180, 2286, 2450]⟩,
  ⟨125, "South African rand to one US dollar, average for May 2027", "", " rand", 2, [1550, 1586, 1611, 1632, 1650, 1667, 1683, 1699, 1715, 1732, 1749, 1769, 1792, 1820, 1862]⟩]
theorem month5_rises : ∀ q ∈ month5, q.cuts.length = 15 ∧ Rising q.cuts := by decide

def month6 : List Question := [
  ⟨126, "Carbon dioxide in the air at Mauna Loa, average for June 2027", "", " parts per million", 2, [43293, 43323, 43344, 43361, 43376, 43389, 43402, 43414, 43426, 43439, 43452, 43467, 43484, 43505, 43535]⟩,
  ⟨127, "How much warmer the whole Earth was in June 2027 than the 1951 to 1980 average", "", " degrees C", 2, [144, 149, 153, 156, 159, 162, 164, 166, 169, 171, 173, 176, 179, 183, 189]⟩,
  ⟨128, "Area of the Arctic Ocean covered by sea ice, average for June 2027", "", " million square kilometres", 2, [1036, 1046, 1053, 1058, 1063, 1068, 1072, 1076, 1080, 1084, 1089, 1093, 1099, 1106, 1116]⟩,
  ⟨129, "Area of sea ice around Antarctica, average for June 2027", "", " million square kilometres", 2, [1128, 1162, 1185, 1204, 1221, 1236, 1250, 1264, 1278, 1292, 1308, 1324, 1343, 1366, 1401]⟩,
  ⟨130, "Earthquakes of magnitude 5 or more, worldwide, in June 2027", "", " earthquakes", 0, [119, 129, 137, 144, 150, 156, 161, 167, 173, 179, 186, 194, 204, 216, 235]⟩,
  ⟨131, "Mean number of sunspots in June 2027", "", " sunspots", 1, [259, 316, 361, 403, 443, 484, 525, 569, 617, 670, 732, 805, 897, 1027, 1250]⟩,
  ⟨132, "World food prices in June 2027: the FAO Food Price Index", "", " points", 1, [1096, 1148, 1185, 1216, 1244, 1270, 1295, 1320, 1345, 1372, 1401, 1432, 1470, 1517, 1590]⟩,
  ⟨133, "World price of wheat, average for June 2027", "US$", " a tonne", 1, [1424, 1543, 1630, 1705, 1772, 1836, 1899, 1963, 2029, 2098, 2174, 2261, 2363, 2497, 2706]⟩,
  ⟨134, "How much ten large newspapers wrote of war and the threat of war in June 2027: the Geopolitical Risk Index", "", " points", 2, [9207, 10395, 11297, 12083, 12814, 13522, 14230, 14956, 15718, 16541, 17455, 18511, 19798, 21516, 24292]⟩,
  ⟨135, "How unsure the world was about economic policy in June 2027: the Global Economic Policy Uncertainty Index, current prices", "", " points", 1, [1914, 2156, 2340, 2499, 2648, 2791, 2934, 3081, 3235, 3401, 3585, 3798, 4057, 4402, 4958]⟩,
  ⟨136, "Rockets launched towards orbit, worldwide, in June 2027, failures included", "", " launches", 0, [19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 34]⟩,
  ⟨137, "What TSMC, maker of most of the world's advanced chips, sold in June 2027", "", " million Taiwan dollars", 0, [489153, 513444, 530798, 545247, 558186, 570309, 582048, 593727, 605641, 618107, 631532, 646519, 664117, 686563, 720658]⟩,
  ⟨138, "New papers sent to arXiv in June 2027", "", " papers", 0, [33071, 34339, 35237, 35980, 36641, 37257, 37852, 38440, 39038, 39660, 40328, 41069, 41935, 43031, 44682]⟩,
  ⟨139, "How much US consumer prices rose over the twelve months to June 2027", "", " per cent", 2, [113, 178, 222, 259, 290, 319, 346, 373, 400, 427, 456, 487, 524, 568, 633]⟩,
  ⟨140, "What the US government paid to borrow for ten years, average for June 2027", "", " per cent", 2, [399, 424, 441, 454, 466, 477, 487, 497, 507, 517, 528, 540, 553, 570, 595]⟩,
  ⟨141, "Last published level of Lake Kariba in June 2027", "", " metres above the sea", 2, [47884, 47953, 48000, 48039, 48072, 48103, 48132, 48160, 48188, 48217, 48248, 48281, 48320, 48367, 48436]⟩,
  ⟨142, "Price of Brent crude oil, average for June 2027", "US$", " a barrel", 2, [6756, 7370, 7823, 8210, 8563, 8899, 9231, 9566, 9913, 10282, 10687, 11146, 11697, 12416, 13544]⟩,
  ⟨143, "Price of one bitcoin, average of the daily prices in June 2027", "US$", "", 0, [26753, 31016, 34326, 37256, 40020, 42731, 45471, 48312, 51331, 54622, 58322, 62648, 67997, 75254, 87245]⟩,
  ⟨144, "Volume of world trade in goods in June 2027", "", " points", 1, [1171, 1184, 1194, 1201, 1208, 1214, 1219, 1225, 1231, 1236, 1243, 1249, 1257, 1267, 1281]⟩,
  ⟨145, "People driven from their homes by war and persecution, at the end of 2026", "", " million people", 1, [1156, 1165, 1172, 1177, 1181, 1185, 1189, 1193, 1197, 1201, 1205, 1209, 1214, 1221, 1230]⟩,
  ⟨146, "Computing power of the 500 fastest supercomputers together, June 2027 list", "", " exaflops", 2, [1931, 1973, 2002, 2026, 2046, 2065, 2083, 2100, 2117, 2135, 2154, 2174, 2198, 2227, 2269]⟩,
  ⟨147, "Highest score of any AI model on the Epoch Capabilities Index at the end of June", "", " points", 0, [179, 180, 181, 182, 183, 184, 185, 186, 187, 188, 189, 190, 191, 192, 193]⟩,
  ⟨148, "Planets known beyond the solar system, confirmed by the end of June", "", " planets", 0, [6597, 6628, 6649, 6666, 6681, 6695, 6707, 6720, 6733, 6745, 6759, 6774, 6791, 6812, 6843]⟩,
  ⟨149, "Height of Lake Mead behind Hoover Dam at the end of June 2027", "", " feet above the sea", 2, [102207, 102595, 102861, 103076, 103263, 103435, 103598, 103757, 103916, 104079, 104251, 104438, 104653, 104919, 105307]⟩,
  ⟨150, "World price of all raw materials together, average for June 2027", "", " points", 2, [16472, 17473, 18194, 18798, 19342, 19855, 20353, 20851, 21361, 21897, 22477, 23128, 23896, 24883, 26394]⟩]
theorem month6_rises : ∀ q ∈ month6, q.cuts.length = 15 ∧ Rising q.cuts := by decide

def month7 : List Question := [
  ⟨151, "Carbon dioxide in the air at Mauna Loa, average for July 2027", "", " parts per million", 2, [43063, 43093, 43114, 43131, 43146, 43159, 43172, 43184, 43196, 43209, 43222, 43237, 43254, 43275, 43305]⟩,
  ⟨152, "How much warmer the whole Earth was in July 2027 than the 1951 to 1980 average", "", " degrees C", 2, [142, 149, 153, 157, 160, 162, 165, 168, 170, 173, 176, 179, 183, 187, 193]⟩,
  ⟨153, "Area of the Arctic Ocean covered by sea ice, average for July 2027", "", " million square kilometres", 2, [743, 755, 763, 770, 776, 781, 786, 791, 796, 801, 807, 813, 819, 828, 840]⟩,
  ⟨154, "Area of sea ice around Antarctica, average for July 2027", "", " million square kilometres", 2, [1391, 1426, 1450, 1469, 1486, 1502, 1516, 1531, 1545, 1560, 1575, 1592, 1612, 1636, 1671]⟩,
  ⟨155, "Earthquakes of magnitude 5 or more, worldwide, in July 2027", "", " earthquakes", 0, [119, 129, 137, 144, 150, 156, 161, 167, 173, 179, 186, 194, 204, 216, 235]⟩,
  ⟨156, "Mean number of sunspots in July 2027", "", " sunspots", 1, [245, 303, 350, 393, 436, 478, 522, 569, 621, 678, 745, 824, 926, 1070, 1321]⟩,
  ⟨157, "World food prices in July 2027: the FAO Food Price Index", "", " points", 1, [1077, 1133, 1174, 1207, 1237, 1265, 1293, 1320, 1348, 1377, 1408, 1443, 1485, 1537, 1617]⟩,
  ⟨158, "World price of wheat, average for July 2027", "US$", " a tonne", 1, [1390, 1516, 1608, 1687, 1759, 1827, 1895, 1963, 2034, 2109, 2191, 2284, 2396, 2543, 2772]⟩,
  ⟨159, "How much ten large newspapers wrote of war and the threat of war in July 2027: the Geopolitical Risk Index", "", " points", 2, [8989, 10209, 11141, 11956, 12716, 13455, 14195, 14956, 15757, 16624, 17589, 18707, 20075, 21908, 24883]⟩,
  ⟨160, "How unsure the world was about economic policy in July 2027: the Global Economic Policy Uncertainty Index, current prices", "", " points", 1, [1898, 2143, 2329, 2490, 2641, 2786, 2932, 3081, 3238, 3407, 3595, 3812, 4077, 4430, 5000]⟩,
  ⟨161, "Rockets launched towards orbit, worldwide, in July 2027, failures included", "", " launches", 0, [19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 34]⟩,
  ⟨162, "What TSMC, maker of most of the world's advanced chips, sold in July 2027", "", " million Taiwan dollars", 0, [516667, 542325, 560655, 575916, 589583, 602388, 614787, 627123, 639707, 652874, 667054, 682884, 701473, 725181, 761194]⟩,
  ⟨163, "New papers sent to arXiv in July 2027", "", " papers", 0, [30606, 31780, 32611, 33298, 33910, 34481, 35031, 35575, 36128, 36704, 37322, 38008, 38809, 39824, 41351]⟩,
  ⟨164, "How much US consumer prices rose over the twelve months to July 2027", "", " per cent", 2, [91, 162, 210, 249, 283, 315, 344, 373, 402, 431, 463, 497, 536, 584, 655]⟩,
  ⟨165, "What the US government paid to borrow for ten years, average for July 2027", "", " per cent", 2, [394, 420, 437, 452, 464, 476, 486, 497, 508, 518, 530, 542, 557, 574, 600]⟩,
  ⟨166, "Last published level of Lake Kariba in July 2027", "", " metres above the sea", 2, [47874, 47943, 47990, 48029, 48062, 48093, 48122, 48150, 48178, 48207, 48238, 48271, 48310, 48357, 48426]⟩,
  ⟨167, "Price of Brent crude oil, average for July 2027", "US$", " a barrel", 2, [6573, 7220, 7700, 8111, 8488, 8849, 9205, 9566, 9941, 10341, 10781, 11282, 11884, 12674, 13921]⟩,
  ⟨168, "Price of one bitcoin, average of the daily prices in July 2027", "US$", "", 0, [24981, 29462, 32992, 36151, 39156, 42127, 45153, 48312, 51692, 55405, 59610, 64564, 70745, 79221, 93433]⟩,
  ⟨169, "Volume of world trade in goods in July 2027", "", " points", 1, [1165, 1180, 1190, 1198, 1206, 1212, 1219, 1225, 1231, 1238, 1245, 1252, 1261, 1272, 1288]⟩,
  ⟨170, "People who went hungry in 2026, as the UN counts them in its 2027 report, middle estimate", "", " million people", 0, [614, 620, 625, 629, 632, 635, 637, 640, 643, 645, 648, 651, 655, 660, 666]⟩,
  ⟨171, "Goals scored in the whole Africa Cup of Nations, shoot-outs left out", "", " goals", 0, [95, 99, 102, 105, 107, 108, 110, 112, 114, 116, 117, 119, 122, 125, 129]⟩,
  ⟨172, "Goals scored in the whole Women's World Cup, shoot-outs left out", "", " goals", 0, [143, 148, 151, 154, 157, 159, 161, 163, 165, 167, 169, 172, 175, 178, 183]⟩,
  ⟨173, "Japanese yen to one US dollar, average for July 2027", "", " yen", 1, [1398, 1444, 1476, 1503, 1526, 1548, 1569, 1590, 1611, 1633, 1656, 1682, 1713, 1751, 1808]⟩,
  ⟨174, "New biology papers posted on bioRxiv in July 2027", "", " papers", 0, [4937, 5032, 5098, 5153, 5201, 5245, 5287, 5329, 5371, 5414, 5460, 5511, 5569, 5643, 5752]⟩,
  ⟨175, "World price of maize, average for July 2027", "US$", " a tonne", 1, [1612, 1723, 1803, 1871, 1932, 1990, 2046, 2103, 2161, 2222, 2289, 2364, 2453, 2567, 2744]⟩]
theorem month7_rises : ∀ q ∈ month7, q.cuts.length = 15 ∧ Rising q.cuts := by decide

def month8 : List Question := [
  ⟨176, "Carbon dioxide in the air at Mauna Loa, average for August 2027", "", " parts per million", 2, [42905, 42935, 42956, 42973, 42988, 43001, 43014, 43026, 43038, 43051, 43064, 43079, 43096, 43117, 43147]⟩,
  ⟨177, "How much warmer the whole Earth was in August 2027 than the 1951 to 1980 average", "", " degrees C", 2, [147, 153, 158, 161, 164, 167, 169, 172, 175, 177, 180, 183, 186, 191, 197]⟩,
  ⟨178, "Area of the Arctic Ocean covered by sea ice, average for August 2027", "", " million square kilometres", 2, [490, 504, 514, 522, 529, 536, 542, 548, 554, 560, 567, 574, 582, 592, 607]⟩,
  ⟨179, "Area of sea ice around Antarctica, average for August 2027", "", " million square kilometres", 2, [1596, 1626, 1646, 1662, 1677, 1690, 1702, 1714, 1726, 1739, 1752, 1766, 1782, 1803, 1832]⟩,
  ⟨180, "Earthquakes of magnitude 5 or more, worldwide, in August 2027", "", " earthquakes", 0, [119, 129, 137, 144, 150, 156, 161, 167, 173, 179, 186, 194, 204, 216, 235]⟩,
  ⟨181, "Mean number of sunspots in August 2027", "", " sunspots", 1, [233, 291, 339, 384, 428, 473, 520, 569, 624, 686, 757, 844, 955, 1114, 1393]⟩,
  ⟨182, "World food prices in August 2027: the FAO Food Price Index", "", " points", 1, [1060, 1120, 1163, 1199, 1231, 1261, 1291, 1320, 1350, 1381, 1415, 1453, 1498, 1556, 1643]⟩,
  ⟨183, "World price of wheat, average for August 2027", "US$", " a tonne", 1, [1362, 1493, 1589, 1672, 1747, 1820, 1891, 1963, 2038, 2118, 2205, 2305, 2425, 2582, 2829]⟩,
  ⟨184, "How much ten large newspapers wrote of war and the threat of war in August 2027: the Geopolitical Risk Index", "", " points", 2, [9190, 10381, 11285, 12073, 12806, 13517, 14227, 14956, 15721, 16547, 17465, 18526, 19819, 21546, 24337]⟩,
  ⟨185, "How unsure the world was about economic policy in August 2027: the Global Economic Policy Uncertainty Index, current prices", "", " points", 1, [1876, 2124, 2312, 2477, 2630, 2779, 2928, 3081, 3242, 3416, 3609, 3832, 4105, 4470, 5061]⟩,
  ⟨186, "Rockets launched towards orbit, worldwide, in August 2027, failures included", "", " launches", 0, [19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 34]⟩,
  ⟨187, "What TSMC, maker of most of the world's advanced chips, sold in August 2027", "", " million Taiwan dollars", 0, [568851, 597100, 617281, 634084, 649131, 663230, 676882, 690464, 704318, 718815, 734427, 751856, 772322, 798425, 838075]⟩,
  ⟨188, "New papers sent to arXiv in August 2027", "", " papers", 0, [32176, 33410, 34283, 35006, 35649, 36249, 36827, 37400, 37981, 38587, 39237, 39958, 40800, 41867, 43473]⟩,
  ⟨189, "How much US consumer prices rose over the twelve months to August 2027", "", " per cent", 2, [71, 146, 198, 240, 277, 310, 342, 373, 404, 436, 469, 506, 548, 600, 675]⟩,
  ⟨190, "What the US government paid to borrow for ten years, average for August 2027", "", " per cent", 2, [388, 415, 434, 449, 462, 474, 486, 497, 508, 520, 532, 545, 560, 579, 606]⟩,
  ⟨191, "Last published level of Lake Kariba in August 2027", "", " metres above the sea", 2, [47824, 47893, 47940, 47979, 48012, 48043, 48072, 48100, 48128, 48157, 48188, 48221, 48260, 48307, 48376]⟩,
  ⟨192, "Price of Brent crude oil, average for August 2027", "US$", " a barrel", 2, [6405, 7081, 7585, 8019, 8418, 8801, 9180, 9566, 9968, 10397, 10870, 11411, 12064, 12923, 14288]⟩,
  ⟨193, "Price of one bitcoin, average of the daily prices in August 2027", "US$", "", 0, [23585, 28219, 31913, 35248, 38445, 41627, 44887, 48312, 51998, 56071, 60712, 66217, 73137, 82711, 98961]⟩,
  ⟨194, "Volume of world trade in goods in August 2027", "", " points", 1, [1159, 1175, 1186, 1195, 1203, 1211, 1218, 1225, 1232, 1239, 1247, 1255, 1265, 1277, 1295]⟩,
  ⟨195, "How confident American shoppers feel, final index for August 2027", "", " index points", 1, [440, 468, 489, 506, 521, 536, 550, 564, 579, 594, 610, 629, 651, 680, 723]⟩,
  ⟨196, "Price of natural gas at Henry Hub, average for August 2027", "US$", " a million BTU", 2, [128, 159, 184, 208, 230, 253, 277, 303, 331, 362, 398, 442, 498, 577, 715]⟩,
  ⟨197, "World price of copper, average for August 2027", "US$", " a tonne", 0, [10343, 10975, 11431, 11813, 12156, 12480, 12795, 13110, 13433, 13772, 14138, 14550, 15036, 15660, 16617]⟩,
  ⟨198, "New articles started on the English Wikipedia in August 2027", "", " articles", 0, [14818, 15211, 15487, 15714, 15914, 16100, 16279, 16454, 16632, 16816, 17013, 17230, 17482, 17799, 18271]⟩,
  ⟨199, "World price of rice, average for August 2027", "US$", " a tonne", 1, [3181, 3447, 3642, 3808, 3959, 4102, 4243, 4385, 4532, 4687, 4857, 5050, 5280, 5579, 6045]⟩,
  ⟨200, "How nervous Wall Street was in August 2027: average of the daily VIX closes", "", " index points", 2, [1409, 1510, 1584, 1645, 1701, 1754, 1806, 1858, 1912, 1968, 2029, 2098, 2180, 2286, 2450]⟩]
theorem month8_rises : ∀ q ∈ month8, q.cuts.length = 15 ∧ Rising q.cuts := by decide

def month9 : List Question := [
  ⟨201, "Carbon dioxide in the air at Mauna Loa, average for September 2027", "", " parts per million", 2, [42757, 42787, 42808, 42825, 42840, 42853, 42866, 42878, 42890, 42903, 42916, 42931, 42948, 42969, 42999]⟩,
  ⟨202, "How much warmer the whole Earth was in September 2027 than the 1951 to 1980 average", "", " degrees C", 2, [140, 149, 154, 159, 163, 167, 170, 174, 177, 180, 184, 188, 193, 198, 207]⟩,
  ⟨203, "Area of the Arctic Ocean covered by sea ice, average for September 2027", "", " million square kilometres", 2, [394, 411, 423, 432, 440, 448, 455, 462, 469, 476, 483, 491, 501, 512, 529]⟩,
  ⟨204, "Area of sea ice around Antarctica, average for September 2027", "", " million square kilometres", 2, [1703, 1726, 1741, 1754, 1765, 1775, 1784, 1793, 1803, 1812, 1822, 1833, 1845, 1861, 1883]⟩,
  ⟨205, "Earthquakes of magnitude 5 or more, worldwide, in September 2027", "", " earthquakes", 0, [119, 129, 137, 144, 150, 156, 161, 167, 173, 179, 186, 194, 204, 216, 235]⟩,
  ⟨206, "Mean number of sunspots in September 2027", "", " sunspots", 1, [218, 277, 327, 373, 419, 466, 516, 569, 628, 695, 773, 868, 992, 1170, 1487]⟩,
  ⟨207, "World food prices in September 2027: the FAO Food Price Index", "", " points", 1, [1046, 1108, 1154, 1192, 1226, 1258, 1289, 1320, 1352, 1385, 1422, 1462, 1510, 1572, 1666]⟩,
  ⟨208, "World price of wheat, average for September 2027", "US$", " a tonne", 1, [1338, 1473, 1573, 1659, 1737, 1813, 1887, 1963, 2042, 2126, 2218, 2323, 2450, 2616, 2880]⟩,
  ⟨209, "How much ten large newspapers wrote of war and the threat of war in September 2027: the Geopolitical Risk Index", "", " points", 2, [9281, 10458, 11350, 12126, 12847, 13545, 14241, 14956, 15705, 16513, 17411, 18446, 19707, 21388, 24099]⟩,
  ⟨210, "How unsure the world was about economic policy in September 2027: the Global Economic Policy Uncertainty Index, current prices", "", " points", 1, [1853, 2105, 2296, 2464, 2620, 2772, 2925, 3081, 3246, 3424, 3623, 3852, 4134, 4510, 5122]⟩,
  ⟨211, "Rockets launched towards orbit, worldwide, in September 2027, failures included", "", " launches", 0, [19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 34]⟩,
  ⟨212, "What TSMC, maker of most of the world's advanced chips, sold in September 2027", "", " million Taiwan dollars", 0, [565592, 593680, 613745, 630452, 645413, 659431, 673004, 686508, 700283, 714698, 730220, 747549, 767898, 793852, 833275]⟩,
  ⟨213, "New papers sent to arXiv in September 2027", "", " papers", 0, [41661, 43259, 44390, 45326, 46159, 46936, 47684, 48426, 49179, 49963, 50804, 51738, 52828, 54209, 56289]⟩,
  ⟨214, "How much US consumer prices rose over the twelve months to September 2027", "", " per cent", 2, [52, 132, 187, 232, 271, 306, 340, 373, 406, 440, 475, 514, 559, 614, 694]⟩,
  ⟨215, "What the US government paid to borrow for ten years, average for September 2027", "", " per cent", 2, [383, 411, 431, 447, 461, 473, 485, 497, 509, 521, 533, 547, 563, 583, 611]⟩,
  ⟨216, "Last published level of Lake Kariba in September 2027", "", " metres above the sea", 2, [47764, 47833, 47880, 47919, 47952, 47983, 48012, 48040, 48068, 48097, 48128, 48161, 48200, 48247, 48316]⟩,
  ⟨217, "Price of Brent crude oil, average for September 2027", "US$", " a barrel", 2, [6291, 6987, 7507, 7956, 8370, 8769, 9164, 9566, 9986, 10436, 10932, 11501, 12189, 13097, 14545]⟩,
  ⟨218, "Price of one bitcoin, average of the daily prices in September 2027", "US$", "", 0, [22172, 26941, 30793, 34304, 37695, 41096, 44604, 48312, 52329, 56795, 61919, 68041, 75798, 86635, 105271]⟩,
  ⟨219, "Volume of world trade in goods in September 2027", "", " points", 1, [1154, 1171, 1183, 1193, 1202, 1210, 1218, 1225, 1233, 1240, 1249, 1258, 1268, 1281, 1300]⟩,
  ⟨220, "Smallest area of Arctic sea ice on any day this summer", "", " million square kilometres", 2, [390, 404, 413, 421, 427, 434, 439, 445, 451, 456, 463, 469, 477, 486, 500]⟩,
  ⟨221, "South African rand to one US dollar, average for September 2027", "", " rand", 2, [1503, 1550, 1583, 1610, 1634, 1656, 1678, 1699, 1720, 1743, 1767, 1793, 1824, 1863, 1921]⟩,
  ⟨222, "Height of Lake Mead behind Hoover Dam at the end of September 2027", "", " feet above the sea", 2, [101942, 102417, 102742, 103005, 103235, 103445, 103645, 103840, 104034, 104234, 104444, 104674, 104937, 105262, 105737]⟩,
  ⟨223, "World price of all raw materials together, average for September 2027", "", " points", 2, [15439, 16644, 17525, 18270, 18947, 19589, 20218, 20851, 21504, 22194, 22946, 23796, 24808, 26121, 28160]⟩,
  ⟨224, "Japanese yen to one US dollar, average for September 2027", "", " yen", 1, [1371, 1423, 1459, 1490, 1517, 1542, 1566, 1590, 1614, 1640, 1667, 1697, 1732, 1777, 1844]⟩,
  ⟨225, "New biology papers posted on bioRxiv in September 2027", "", " papers", 0, [5331, 5433, 5505, 5564, 5615, 5663, 5709, 5754, 5799, 5846, 5895, 5950, 6014, 6093, 6210]⟩]
theorem month9_rises : ∀ q ∈ month9, q.cuts.length = 15 ∧ Rising q.cuts := by decide

def month10 : List Question := [
  ⟨226, "Carbon dioxide in the air at Mauna Loa, average for October 2027", "", " parts per million", 2, [42819, 42849, 42870, 42887, 42902, 42915, 42928, 42940, 42952, 42965, 42978, 42993, 43010, 43031, 43061]⟩,
  ⟨227, "How much warmer the whole Earth was in October 2027 than the 1951 to 1980 average", "", " degrees C", 2, [145, 153, 159, 163, 167, 171, 174, 178, 181, 185, 188, 192, 197, 202, 211]⟩,
  ⟨228, "Area of the Arctic Ocean covered by sea ice, average for October 2027", "", " million square kilometres", 2, [553, 575, 591, 603, 614, 624, 633, 643, 652, 661, 671, 682, 695, 710, 733]⟩,
  ⟨229, "Area of sea ice around Antarctica, average for October 2027", "", " million square kilometres", 2, [1630, 1659, 1678, 1694, 1707, 1720, 1732, 1743, 1755, 1767, 1779, 1793, 1809, 1828, 1856]⟩,
  ⟨230, "Earthquakes of magnitude 5 or more, worldwide, in October 2027", "", " earthquakes", 0, [119, 129, 137, 144, 150, 156, 161, 167, 173, 179, 186, 194, 204, 216, 235]⟩,
  ⟨231, "Mean number of sunspots in October 2027", "", " sunspots", 1, [204, 264, 314, 363, 411, 460, 513, 569, 633, 705, 790, 894, 1031, 1230, 1590]⟩,
  ⟨232, "World food prices in October 2027: the FAO Food Price Index", "", " points", 1, [1032, 1098, 1145, 1185, 1221, 1254, 1287, 1320, 1354, 1389, 1428, 1471, 1522, 1587, 1688]⟩,
  ⟨233, "World price of wheat, average for October 2027", "US$", " a tonne", 1, [1315, 1453, 1557, 1646, 1728, 1806, 1884, 1963, 2045, 2133, 2230, 2341, 2475, 2651, 2931]⟩,
  ⟨234, "How much ten large newspapers wrote of war and the threat of war in October 2027: the Geopolitical Risk Index", "", " points", 2, [9242, 10424, 11322, 12103, 12829, 13533, 14235, 14956, 15712, 16528, 17434, 18480, 19755, 21456, 24202]⟩,
  ⟨235, "How unsure the world was about economic policy in October 2027: the Global Economic Policy Uncertainty Index, current prices", "", " points", 1, [1814, 2071, 2268, 2441, 2603, 2760, 2918, 3081, 3253, 3439, 3647, 3889, 4185, 4583, 5232]⟩,
  ⟨236, "Rockets launched towards orbit, worldwide, in October 2027, failures included", "", " launches", 0, [19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 34]⟩,
  ⟨237, "What TSMC, maker of most of the world's advanced chips, sold in October 2027", "", " million Taiwan dollars", 0, [648502, 680707, 703714, 722870, 740024, 756097, 771660, 787143, 802938, 819465, 837263, 857132, 880464, 910222, 955424]⟩,
  ⟨238, "New papers sent to arXiv in October 2027", "", " papers", 0, [43508, 45177, 46358, 47335, 48205, 49016, 49798, 50572, 51358, 52177, 53055, 54031, 55169, 56612, 58783]⟩,
  ⟨239, "How much US consumer prices rose over the twelve months to October 2027", "", " per cent", 2, [33, 118, 177, 224, 265, 302, 338, 373, 408, 444, 481, 522, 569, 628, 713]⟩,
  ⟨240, "What the US government paid to borrow for ten years, average for October 2027", "", " per cent", 2, [378, 408, 428, 445, 459, 472, 485, 497, 509, 522, 535, 549, 566, 586, 616]⟩,
  ⟨241, "Last published level of Lake Kariba in October 2027", "", " metres above the sea", 2, [47694, 47763, 47810, 47849, 47882, 47913, 47942, 47970, 47998, 48027, 48058, 48091, 48130, 48177, 48246]⟩,
  ⟨242, "Price of Brent crude oil, average for October 2027", "US$", " a barrel", 2, [6218, 6926, 7457, 7916, 8339, 8747, 9153, 9566, 9998, 10461, 10973, 11560, 12272, 13213, 14716]⟩,
  ⟨243, "Price of one bitcoin, average of the daily prices in October 2027", "US$", "", 0, [21027, 25891, 29863, 33513, 37064, 40646, 44362, 48312, 52614, 57424, 62974, 69646, 78158, 90148, 111002]⟩,
  ⟨244, "Volume of world trade in goods in October 2027", "", " points", 1, [1149, 1168, 1181, 1191, 1200, 1209, 1217, 1225, 1233, 1241, 1250, 1260, 1271, 1285, 1306]⟩,
  ⟨245, "Asteroids that passed closer to Earth than the Moon in October 2027", "", " asteroids", 0, [5, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 21, 23]⟩,
  ⟨246, "Largest size of the ozone hole over Antarctica on any day of 2027", "", " million square kilometres", 1, [214, 223, 228, 233, 237, 241, 245, 248, 251, 255, 259, 263, 268, 273, 282]⟩,
  ⟨247, "How much the IMF expects the world economy to grow in 2027, in its October 2027 outlook", "", " per cent", 1, [26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40]⟩,
  ⟨248, "World price of maize, average for October 2027", "US$", " a tonne", 1, [1532, 1658, 1751, 1830, 1901, 1969, 2036, 2103, 2172, 2246, 2326, 2417, 2526, 2667, 2887]⟩,
  ⟨249, "How confident American shoppers feel, final index for October 2027", "", " index points", 1, [425, 456, 479, 498, 515, 532, 548, 564, 581, 598, 617, 639, 664, 697, 748]⟩,
  ⟨250, "Price of natural gas at Henry Hub, average for October 2027", "US$", " a million BTU", 2, [126, 157, 182, 206, 229, 252, 277, 303, 332, 364, 401, 446, 504, 586, 730]⟩]
theorem month10_rises : ∀ q ∈ month10, q.cuts.length = 15 ∧ Rising q.cuts := by decide

def month11 : List Question := [
  ⟨251, "Carbon dioxide in the air at Mauna Loa, average for November 2027", "", " parts per million", 2, [43068, 43098, 43119, 43136, 43151, 43164, 43177, 43189, 43201, 43214, 43227, 43242, 43259, 43280, 43310]⟩,
  ⟨252, "How much warmer the whole Earth was in November 2027 than the 1951 to 1980 average", "", " degrees C", 2, [141, 151, 157, 162, 167, 171, 175, 179, 183, 187, 191, 196, 201, 207, 217]⟩,
  ⟨253, "Area of the Arctic Ocean covered by sea ice, average for November 2027", "", " million square kilometres", 2, [875, 892, 904, 914, 922, 930, 937, 945, 952, 959, 967, 975, 985, 997, 1015]⟩,
  ⟨254, "Area of sea ice around Antarctica, average for November 2027", "", " million square kilometres", 2, [1398, 1423, 1440, 1454, 1467, 1478, 1488, 1499, 1509, 1520, 1531, 1543, 1557, 1575, 1600]⟩,
  ⟨255, "Earthquakes of magnitude 5 or more, worldwide, in November 2027", "", " earthquakes", 0, [119, 129, 137, 144, 150, 156, 161, 167, 173, 179, 186, 194, 204, 216, 235]⟩,
  ⟨256, "Mean number of sunspots in November 2027", "", " sunspots", 1, [199, 259, 310, 358, 407, 458, 511, 569, 634, 709, 796, 905, 1047, 1254, 1632]⟩,
  ⟨257, "World food prices in November 2027: the FAO Food Price Index", "", " points", 1, [1020, 1088, 1137, 1178, 1216, 1251, 1286, 1320, 1355, 1393, 1433, 1479, 1532, 1602, 1709]⟩,
  ⟨258, "World price of wheat, average for November 2027", "US$", " a tonne", 1, [1295, 1437, 1544, 1635, 1720, 1801, 1881, 1963, 2048, 2140, 2241, 2357, 2496, 2681, 2974]⟩,
  ⟨259, "How much ten large newspapers wrote of war and the threat of war in November 2027: the Geopolitical Risk Index", "", " points", 2, [9172, 10365, 11272, 12063, 12798, 13511, 14224, 14956, 15724, 16554, 17476, 18542, 19842, 21579, 24386]⟩,
  ⟨260, "How unsure the world was about economic policy in November 2027: the Global Economic Policy Uncertainty Index, current prices", "", " points", 1, [1803, 2062, 2260, 2434, 2597, 2757, 2916, 3081, 3255, 3444, 3655, 3899, 4200, 4604, 5265]⟩,
  ⟨261, "Rockets launched towards orbit, worldwide, in November 2027, failures included", "", " launches", 0, [19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 34]⟩,
  ⟨262, "What TSMC, maker of most of the world's advanced chips, sold in November 2027", "", " million Taiwan dollars", 0, [620897, 651730, 673758, 692098, 708522, 723911, 738811, 753636, 768758, 784582, 801622, 820645, 842984, 871475, 914753]⟩,
  ⟨263, "New papers sent to arXiv in November 2027", "", " papers", 0, [27317, 28811, 29882, 30776, 31579, 32334, 33065, 33795, 34540, 35322, 36165, 37109, 38220, 39641, 41808]⟩,
  ⟨264, "How much US consumer prices rose over the twelve months to November 2027", "", " per cent", 2, [18, 107, 168, 217, 260, 299, 337, 373, 409, 447, 486, 529, 578, 639, 728]⟩,
  ⟨265, "What the US government paid to borrow for ten years, average for November 2027", "", " per cent", 2, [373, 404, 425, 442, 457, 471, 484, 497, 510, 523, 537, 552, 569, 590, 621]⟩,
  ⟨266, "Last published level of Lake Kariba in November 2027", "", " metres above the sea", 2, [47604, 47673, 47720, 47759, 47792, 47823, 47852, 47880, 47908, 47937, 47968, 48001, 48040, 48087, 48156]⟩,
  ⟨267, "Price of Brent crude oil, average for November 2027", "US$", " a barrel", 2, [6168, 6884, 7422, 7887, 8318, 8733, 9145, 9566, 10006, 10479, 11002, 11602, 12329, 13294, 14836]⟩,
  ⟨268, "Price of one bitcoin, average of the daily prices in November 2027", "US$", "", 0, [20021, 24957, 29029, 32799, 36490, 40234, 44139, 48312, 52879, 58011, 63965, 71163, 80405, 93523, 116578]⟩,
  ⟨269, "Volume of world trade in goods in November 2027", "", " points", 1, [1147, 1166, 1179, 1190, 1200, 1208, 1217, 1225, 1233, 1242, 1251, 1261, 1273, 1287, 1309]⟩,
  ⟨270, "Asteroids that passed closer to Earth than the Moon in November 2027", "", " asteroids", 0, [8, 10, 12, 13, 15, 16, 17, 18, 19, 20, 21, 23, 24, 26, 29]⟩,
  ⟨271, "Carbon dioxide from burning coal, oil and gas and making cement in 2027, as projected by the Global Carbon Budget", "", " billion tonnes", 1, [377, 378, 379, 380, 381, 382, 383, 384, 385, 386, 387, 388, 389, 390, 391]⟩,
  ⟨272, "Computing power of the 500 fastest supercomputers together, November 2027 list", "", " exaflops", 2, [1969, 2041, 2091, 2132, 2167, 2199, 2230, 2260, 2290, 2321, 2353, 2388, 2429, 2479, 2551]⟩,
  ⟨273, "Storms given a name in the Atlantic hurricane season", "", " storms", 0, [6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]⟩,
  ⟨274, "World price of copper, average for November 2027", "US$", " a tonne", 0, [9932, 10646, 11166, 11604, 12000, 12376, 12742, 13110, 13489, 13888, 14322, 14812, 15393, 16144, 17305]⟩,
  ⟨275, "New articles started on the English Wikipedia in November 2027", "", " articles", 0, [14818, 15211, 15487, 15714, 15914, 16100, 16279, 16454, 16632, 16816, 17013, 17230, 17482, 17799, 18271]⟩]
theorem month11_rises : ∀ q ∈ month11, q.cuts.length = 15 ∧ Rising q.cuts := by decide

def month12 : List Question := [
  ⟨276, "Carbon dioxide in the air at Mauna Loa, average for December 2027", "", " parts per million", 2, [43120, 43163, 43192, 43216, 43237, 43256, 43273, 43291, 43309, 43326, 43345, 43366, 43390, 43419, 43462]⟩,
  ⟨277, "How much warmer the whole Earth was in December 2027 than the 1951 to 1980 average", "", " degrees C", 2, [131, 141, 148, 153, 158, 162, 166, 170, 174, 178, 183, 187, 193, 199, 209]⟩,
  ⟨278, "Area of the Arctic Ocean covered by sea ice, average for December 2027", "", " million square kilometres", 2, [1139, 1151, 1159, 1166, 1172, 1177, 1182, 1187, 1192, 1197, 1203, 1208, 1215, 1223, 1235]⟩,
  ⟨279, "Area of sea ice around Antarctica, average for December 2027", "", " million square kilometres", 2, [806, 845, 871, 892, 911, 928, 944, 960, 975, 992, 1009, 1027, 1049, 1075, 1113]⟩,
  ⟨280, "Earthquakes of magnitude 5 or more, worldwide, in December 2027", "", " earthquakes", 0, [119, 129, 137, 144, 150, 156, 161, 167, 173, 179, 186, 194, 204, 216, 235]⟩,
  ⟨281, "Mean number of sunspots in December 2027", "", " sunspots", 1, [188, 248, 300, 350, 400, 452, 508, 569, 638, 717, 811, 927, 1081, 1307, 1725]⟩,
  ⟨282, "World food prices in December 2027: the FAO Food Price Index", "", " points", 1, [1008, 1079, 1130, 1173, 1212, 1248, 1284, 1320, 1357, 1396, 1438, 1486, 1542, 1615, 1728]⟩,
  ⟨283, "World price of wheat, average for December 2027", "US$", " a tonne", 1, [1277, 1422, 1531, 1625, 1712, 1795, 1878, 1963, 2051, 2146, 2251, 2371, 2517, 2709, 3017]⟩,
  ⟨284, "How much ten large newspapers wrote of war and the threat of war in December 2027: the Geopolitical Risk Index", "", " points", 2, [9110, 10313, 11228, 12027, 12771, 13492, 14214, 14956, 15735, 16577, 17514, 18597, 19920, 21688, 24551]⟩,
  ⟨285, "How unsure the world was about economic policy in December 2027: the Global Economic Policy Uncertainty Index, current prices", "", " points", 1, [1743, 2010, 2217, 2399, 2570, 2737, 2906, 3081, 3266, 3468, 3694, 3957, 4282, 4722, 5445]⟩,
  ⟨286, "Rockets launched towards orbit, worldwide, in December 2027, failures included", "", " launches", 0, [19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 34]⟩,
  ⟨287, "What TSMC, maker of most of the world's advanced chips, sold in December 2027", "", " million Taiwan dollars", 0, [458192, 490699, 514317, 534227, 552244, 569282, 585924, 602619, 619790, 637909, 657590, 679767, 706082, 740066, 792571]⟩,
  ⟨288, "New papers sent to arXiv in December 2027", "", " papers", 0, [29175, 30770, 31915, 32870, 33728, 34533, 35314, 36093, 36890, 37724, 38625, 39633, 40819, 42337, 44652]⟩,
  ⟨289, "How much US consumer prices rose over the twelve months to December 2027", "", " per cent", 2, [8, 99, 162, 213, 257, 297, 336, 373, 410, 449, 489, 533, 584, 647, 738]⟩,
  ⟨290, "What the US government paid to borrow for ten years, average for December 2027", "", " per cent", 2, [367, 399, 422, 440, 456, 470, 484, 497, 510, 524, 538, 554, 572, 595, 627]⟩,
  ⟨291, "Last published level of Lake Kariba in December 2027", "", " metres above the sea", 2, [47559, 47631, 47681, 47722, 47757, 47789, 47820, 47850, 47880, 47911, 47943, 47978, 48019, 48069, 48141]⟩,
  ⟨292, "Price of Brent crude oil, average for December 2027", "US$", " a barrel", 2, [6159, 6877, 7416, 7883, 8314, 8730, 9144, 9566, 10008, 10482, 11006, 11609, 12339, 13307, 14857]⟩,
  ⟨293, "Price of one bitcoin, average of the daily prices in December 2027", "US$", "", 0, [19030, 24025, 28189, 32075, 35904, 39812, 43910, 48312, 53155, 58626, 65008, 72768, 82800, 97151, 122648]⟩,
  ⟨294, "People killed by malaria in 2026, as the World Health Organization counts them in its 2027 report", "", " deaths", 0, [607000, 614000, 618000, 621000, 624000, 627000, 629000, 632000, 635000, 637000, 640000, 643000, 646000, 650000, 657000]⟩,
  ⟨295, "Magnitude of the strongest earthquake of 2027", "", "", 1, [74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88]⟩,
  ⟨296, "Major earthquakes of 2027, of magnitude 7 or more", "", " earthquakes", 0, [8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22]⟩,
  ⟨297, "Rockets launched towards orbit in the whole of 2027, failures included", "", " launches", 0, [286, 298, 307, 313, 319, 325, 330, 335, 340, 345, 351, 357, 363, 372, 384]⟩,
  ⟨298, "How much warmer the whole Earth was in 2027 than the 1951 to 1980 average, mean of the twelve months", "", " degrees C", 2, [121, 126, 130, 133, 135, 138, 140, 142, 144, 146, 149, 151, 154, 158, 163]⟩,
  ⟨299, "Highest score of any AI model on the Epoch Capabilities Index at the end of the year", "", " points", 0, [183, 186, 188, 189, 191, 192, 193, 194, 195, 196, 197, 199, 200, 202, 205]⟩,
  ⟨300, "Planets known beyond the solar system, confirmed by the end of the year", "", " planets", 0, [6730, 6787, 6827, 6859, 6887, 6912, 6936, 6960, 6984, 7008, 7033, 7061, 7093, 7133, 7190]⟩]
theorem month12_rises : ∀ q ∈ month12, q.cuts.length = 15 ∧ Rising q.cuts := by decide

def questions : List Question := month1 ++ month2 ++ month3 ++ month4 ++ month5 ++ month6 ++ month7 ++ month8 ++ month9 ++ month10 ++ month11 ++ month12

/-- All 300 questions have fifteen cuts, and they rise. So `exactly_one_range` holds for every one of them. -/
theorem all_rise : ∀ q ∈ questions, q.cuts.length = 15 ∧ Rising q.cuts := by
  intro q h
  simp only [questions, List.mem_append] at h
  rcases h with ((((((((((h | h) | h) | h) | h) | h) | h) | h) | h) | h) | h) | h
  · exact month1_rises q h
  · exact month2_rises q h
  · exact month3_rises q h
  · exact month4_rises q h
  · exact month5_rises q h
  · exact month6_rises q h
  · exact month7_rises q h
  · exact month8_rises q h
  · exact month9_rises q h
  · exact month10_rises q h
  · exact month11_rises q h
  · exact month12_rises q h

set_option maxRecDepth 5000 in
theorem three_hundred : questions.length = 300 := by decide

end Hakata
