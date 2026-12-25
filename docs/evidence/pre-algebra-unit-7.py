"""pre-algebra-unit-7.py: the values of dec-03, pct-01, pct-02 and prop-01, worked out here in exact fractions by the hand method each
lesson teaches (tenths and hundredths, so many per hundred, undoing), never from the keys. unit_vectors.py writes the vectors from them
(run it from the repository's root; `--check` compares and writes nothing)."""
import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from unit_vectors import run  # noqa: E402

EXAMPLES = {
    "dec-03": {
        "A01": ("3 tenths times 2 tenths", F(6, 100)), "B01": ("25 tenths times 14 tenths", F(350, 100)), "B02": ("12 tenths times 35 hundredths", F(420, 1000)),
        "C01": ("72 tenths among 3", F(24, 10)), "D01": ("45 tenths in pieces of 5 tenths", F(9)), "D02": ("360 hundredths in pieces of 24", F(15)),
        "E01": ("exercise 1: 6 x 4 hundredths", F(24, 100)), "E02": ("exercise 2: 35 x 22 hundredths", F(770, 100)), "E03": ("exercise 3: 28 / 7", F(4)),
        "E04": ("exercise 4: 600 / 75", F(8))},
    "pct-01": {
        "A01": ("35 per hundred is 7/20", F(7, 20)), "A02": ("the same as a decimal", F(7, 20)), "B01": ("15% of 240: a tenth, and half of that", F(24 + 12)),
        "B02": ("8% of 225: 1800 hundredths", F(1800, 100)), "C01": ("18 of 24: three quarters", F(75)), "D01": ("50 of 40: the whole and a quarter", F(100 + 25)),
        "E01": ("exercise 1: 55 per hundred is 11/20", F(11, 20)), "E01B": ("and fraction display off", F(11, 20)), "E02": ("exercise 2: three tenths of 70", F(3 * 7)),
        "E03": ("exercise 3: 9 of 40, per hundred", F(225, 10)), "E04": ("exercise 4: 45 and two tenths of it", F(45 + 9))},
    "pct-02": {
        "A01": ("120 and 5% of it", F(120 + 6)), "B01": ("45 less a fifth", F(45 - 9)), "C01": ("a rise of 15 on 75", F(20)), "D01": ("a fall of 25 from 125", F(-20)),
        "D02": ("a rise of 25 on 100", F(25)), "D03": ("200 and 20, less 22", F(200 + 20 - 22)), "F01": ("63 is 7 tenths of it: 9 a tenth", F(9 * 10)),
        "K01": ("the % key: 5% of 120", F(6)), "K02": ("the % typed after the 5: refused", "SYNTAX ERROR"), "K03": ("the %CHG key: 75 to 90", F(20)),
        "E01": ("exercise 1: 90 and 3 tenths of it", F(90 + 27)), "E02": ("exercise 2: 56 less a quarter", F(56 - 14)), "E03": ("exercise 3: 40 on 160", F(25)),
        "E03B": ("and 40 from 200", F(-20)), "E04": ("exercise 4: 8500 / 125", F(68))},
    "prop-01": {
        "A01": ("60 / 8 cups of oats", F(60, 8)), "A02": ("put back: 7.5 to 12", F(625, 1000)), "A03": ("the recipe: 5 to 8", F(625, 1000)),
        "B01": ("7 cm at 2.5 km each", F(175, 10)), "C01": ("60 / 3", F(20)), "E01": ("exercise 1: 36 / 6", F(6)), "E02": ("exercise 2: 12 kg at 1.6", F(192, 10)),
        "E03": ("exercise 3: 18 at 2.5", F(45))},
}
# ID: (note, ALG tokens, RPN tokens, the value by hand)
ITEMS = {
    "dec-03": [
        ("DC3F1", "from before: the bottom of 3/10 x 7/10, typed", "100", "100", 100), ("DC3F1W", "its working: 10 x 10", "10 * 10", "10 ENTER 10 *", 100),
        ("DC3F1A", "slip: the bottoms added", "10 + 10", "10 ENTER 10 +", 20), ("DC3F1B", "slip: the bottom kept", "10", "10", 10),
        ("DC3F2", "from before: 24 x 15, typed", "360", "360", 240 + 120), ("DC3F2W", "its working", "24 * 15", "24 ENTER 15 *", 360),
        ("DC3F2A", "slip: 24 x 1 + 24 x 5", "24 * 1 + 24 * 5", "24 ENTER 1 * 24 ENTER 5 * +", 144),
        ("DC3T1", "twin of A01: 0.4 x 0.7, typed", "0.28", "0.28", F(28, 100)), ("DC3T1W", "its working", "0.4 * 0.7", "0.4 ENTER 0.7 *", F(28, 100)),
        ("DC3T1A", "slip: 28 tenths", "28 / 10", "28 ENTER 10 /", F(28, 10)),
        ("DC3T2", "twin of D01: 5.6 / 0.8, typed", "7", "7", 7), ("DC3T2W", "its working", "5.6 / 0.8", "5.6 ENTER 0.8 /", F(56, 8)),
        ("DC3T2A", "slip: 5.6 / 8", "5.6 / 8", "5.6 ENTER 8 /", F(7, 10)), ("DC3T2B", "slip: 56 / 0.8", "56 / 0.8", "56 ENTER 0.8 /", 70),
        ("DC3M1", "mixed review: 0.5 x 0.09, typed", "0.045", "0.045", F(45, 1000)), ("DC3M1W", "its working", "0.5 * 0.09", "0.5 ENTER 0.09 *", F(45, 1000)),
        ("DC3M1A", "slip: 45 hundredths", "45 / 100", "45 ENTER 100 /", F(45, 100)),
        ("DC3M2", "mixed review: 5 to 8, 40 below, typed", "25", "25", 25), ("DC3M2W", "its working: 40 / 8 x 5", "40 / 8 * 5", "40 ENTER 8 / 5 *", 5 * 5),
        ("DC3M2A", "slip: 32 added to both", "5 + 32", "5 ENTER 32 +", 37),
        ("DC3M3", "mixed review: 3.2 / 0.4, typed", "8", "8", 8), ("DC3M3W", "its working", "3.2 / 0.4", "3.2 ENTER 0.4 /", F(32, 4)),
        ("DC3M3A", "slip: 3.2 / 4", "3.2 / 4", "3.2 ENTER 4 /", F(8, 10)),
        ("DC3M4", "mixed review: 5.0647 to two places, typed", "5.06", "5.06", F(506, 100)), ("DC3M4A", "slip: rounded twice", "5.07", "5.07", F(507, 100))],
    "pct-01": [
        ("PC1F1", "from before: the bottom of 0.08 in simplest form, typed", "25", "25", 25), ("PC1F1W", "its working: 100 / 4", "100 / 4", "100 ENTER 4 /", 25),
        ("PC1F1A", "slip: not simplified", "100", "100", 100), ("PC1F1B", "slip: halved once", "100 / 2", "100 ENTER 2 /", 50),
        ("PC1F2", "from before: 0.3 x 40, typed", "12", "12", 12), ("PC1F2W", "its working", "0.3 * 40", "0.3 ENTER 40 *", F(120, 10)),
        ("PC1F2A", "slip: 3 x 40", "3 * 40", "3 ENTER 40 *", 120),
        ("PC1T1", "twin of A01: 45% as a decimal, typed", "0.45", "0.45", F(45, 100)), ("PC1T1W", "its working: 45 / 100", "45 / 100", "45 ENTER 100 /", F(45, 100)),
        ("PC1T1A", "slip: the sign dropped", "45", "45", 45), ("PC1T1B", "slip: 45 / 1000", "45 / 1000", "45 ENTER 1000 /", F(45, 1000)),
        ("PC1T2", "twin of B01: 35% of 120, typed", "42", "42", 36 + 6), ("PC1T2W", "its working", "0.35 * 120", "0.35 ENTER 120 *", F(35 * 120, 100)),
        ("PC1T2A", "slip: 35 x 120", "35 * 120", "35 ENTER 120 *", 4200), ("PC1T2B", "slip: read as coins", "35", "35", 35),
        ("PC1T3", "twin of D01: 32 of 20, typed", "160", "160", 160), ("PC1T3W", "its working", "32 / 20 * 100", "32 ENTER 20 / 100 *", F(3200, 20)),
        ("PC1T3A", "slip: 20 of 32", "20 / 32 * 100", "20 ENTER 32 / 100 *", F(125, 2)), ("PC1T3B", "slip: the extra 12 alone", "12 / 20 * 100", "12 ENTER 20 / 100 *", 60),
        ("PC1M1", "mixed review: 3% as a decimal, typed", "0.03", "0.03", F(3, 100)), ("PC1M1W", "its working: 3 / 100", "3 / 100", "3 ENTER 100 /", F(3, 100)),
        ("PC1M1A", "slip: 3 tenths", "3 / 10", "3 ENTER 10 /", F(3, 10)),
        ("PC1M2", "mixed review: 4.8 / 0.6, typed", "8", "8", 8), ("PC1M2W", "its working", "4.8 / 0.6", "4.8 ENTER 0.6 /", F(48, 6)),
        ("PC1M2A", "slip: 4.8 / 6", "4.8 / 6", "4.8 ENTER 6 /", F(8, 10)),
        ("PC1M3", "mixed review: 14 of 56, typed", "25", "25", 25), ("PC1M3W", "its working", "14 / 56 * 100", "14 ENTER 56 / 100 *", F(100, 4)),
        ("PC1M3A", "slip: 56 of 14", "56 / 14 * 100", "56 ENTER 14 / 100 *", 400),
        ("PC1M4", "mixed review: 14 coins for 4 m, typed", "3.5", "3.5", F(7, 2)), ("PC1M4W", "its working: 14 / 4", "14 / 4", "14 ENTER 4 /", F(14, 4)),
        ("PC1M4A", "slip: took away", "14 - 4", "14 ENTER 4 -", 10)],
    "pct-02": [
        ("PC2F1", "from before: 20% of 65, typed", "13", "13", 13), ("PC2F1W", "its working", "0.2 * 65", "0.2 ENTER 65 *", F(65, 5)),
        ("PC2F1A", "slip: 2% of 65", "0.02 * 65", "0.02 ENTER 65 *", F(13, 10)),
        ("PC2F2", "from before: 5x = 45, typed", "9", "9", 9), ("PC2F2W", "its working: 45 / 5", "45 / 5", "45 ENTER 5 /", 9),
        ("PC2F2A", "slip: took away 5", "45 - 5", "45 ENTER 5 -", 40),
        ("PC2T1", "twin of A01: 140 up 15%, typed", "161", "161", 140 + 21), ("PC2T1W", "its working", "140 * 1.15", "140 ENTER 1.15 *", 161),
        ("PC2T1A", "slip: only the rise", "140 * 0.15", "140 ENTER 0.15 *", 21), ("PC2T1B", "slip: x 1.5", "140 * 1.5", "140 ENTER 1.5 *", 210),
        ("PC2T2", "twin of C01: 150 down to 120, typed", "20", "20", 20), ("PC2T2W", "its working: 30 of 150", "30 / 150 * 100", "30 ENTER 150 / 100 *", F(3000, 150)),
        ("PC2T2A", "slip: 30 of 120", "30 / 120 * 100", "30 ENTER 120 / 100 *", 25), ("PC2T2B", "slip: the coins", "150 - 120", "150 ENTER 120 -", 30),
        ("PC2T3", "twin of F01: 108 after 10% off, typed", "120", "120", 120), ("PC2T3W", "its working: 108 / 0.9", "108 / 0.9", "108 ENTER 0.9 /", F(1080, 9)),
        ("PC2T3A", "slip: 108 x 1.1", "108 * 1.1", "108 ENTER 1.1 *", F(1188, 10)),
        ("PC2M1", "mixed review: 250 less 4%, typed", "240", "240", 240), ("PC2M1W", "its working", "250 * 0.96", "250 ENTER 0.96 *", 250 - 10),
        ("PC2M1A", "slip: only the 4%", "250 * 0.04", "250 ENTER 0.04 *", 10), ("PC2M1B", "slip: 4% as 0.4", "250 * 0.6", "250 ENTER 0.6 *", 150),
        ("PC2M2", "mixed review: 0.7 x 0.08, typed", "0.056", "0.056", F(56, 1000)), ("PC2M2W", "its working", "0.7 * 0.08", "0.7 ENTER 0.08 *", F(56, 1000)),
        ("PC2M2A", "slip: 56 hundredths", "56 / 100", "56 ENTER 100 /", F(56, 100)),
        ("PC2M3", "mixed review: 36 of 45, typed", "80", "80", 80), ("PC2M3W", "its working", "36 / 45 * 100", "36 ENTER 45 / 100 *", F(400, 5)),
        ("PC2M3A", "slip: 45 of 36", "45 / 36 * 100", "45 ENTER 36 / 100 *", 125),
        ("PC2M4", "mixed review: 72 after 40% off, typed", "120", "120", 120), ("PC2M4W", "its working: 72 / 0.6", "72 / 0.6", "72 ENTER 0.6 /", F(720, 6)),
        ("PC2M4A", "slip: 72 x 1.4", "72 * 1.4", "72 ENTER 1.4 *", F(1008, 10))],
    "prop-01": [
        ("PP1F1", "from before: 3 to 7, 12 above, typed", "28", "28", 28), ("PP1F1W", "its working: 12 / 3 x 7", "12 / 3 * 7", "12 ENTER 3 / 7 *", 4 * 7),
        ("PP1F1A", "slip: 9 added to both", "7 + 9", "7 ENTER 9 +", 16),
        ("PP1F2", "from before: x/6 = 7, typed", "42", "42", 42), ("PP1F2W", "its working: 7 x 6", "7 * 6", "7 ENTER 6 *", 42), ("PP1F2A", "slip: added 6", "7 + 6", "7 ENTER 6 +", 13),
        ("PP1T1", "twin of A01: x/15 = 4/6, typed", "10", "10", 10), ("PP1T1W", "its working: 60 / 6", "4 * 15 / 6", "4 ENTER 15 * 6 /", F(60, 6)),
        ("PP1T1A", "slip: 9 added to both", "4 + 9", "4 ENTER 9 +", 13), ("PP1T1B", "slip: 6/4 of 15", "6 / 4 * 15", "6 ENTER 4 / 15 *", F(45, 2)),
        ("PP1T2", "twin of C01: 20/x = 4/5, typed", "25", "25", 25), ("PP1T2W", "its working: 100 / 4", "5 * 20 / 4", "5 ENTER 20 * 4 /", F(100, 4)),
        ("PP1T2A", "slip: 4/5 of 20", "4 / 5 * 20", "4 ENTER 5 / 20 *", 16),
        ("PP1Q1", "4 loaves in one oven, typed", "35", "35", 35), ("PP1Q1A", "slip: 4 x 35", "4 * 35", "4 ENTER 35 *", 140),
        ("PP1M1", "mixed review: x/35 = 3/5, typed", "21", "21", 21), ("PP1M1W", "its working: 105 / 5", "3 * 35 / 5", "3 ENTER 35 * 5 /", F(105, 5)),
        ("PP1M1A", "slip: 30 added to both", "3 + 30", "3 ENTER 30 +", 33),
        ("PP1M2", "mixed review: 45% of 60, typed", "27", "27", 27), ("PP1M2W", "its working", "0.45 * 60", "0.45 ENTER 60 *", F(2700, 100)), ("PP1M2A", "slip: the percent itself", "45", "45", 45),
        ("PP1M3", "mixed review: 21/x = 7/4, typed", "12", "12", 12), ("PP1M3W", "its working: 84 / 7", "4 * 21 / 7", "4 ENTER 21 * 7 /", F(84, 7)),
        ("PP1M3A", "slip: 7/4 of 21", "7 / 4 * 21", "7 ENTER 4 / 21 *", F(147, 4)),
        ("PP1M4", "mixed review: 22 of 55, typed", "40", "40", 40), ("PP1M4W", "its working", "22 / 55 * 100", "22 ENTER 55 / 100 *", F(200, 5)),
        ("PP1M4A", "slip: 55 of 22", "55 / 22 * 100", "55 ENTER 22 / 100 *", 250),
        ("CPP7A", "checkpoint: 0.6 x 0.05, typed", "0.03", "0.03", F(30, 1000)), ("CPP7AW", "its working", "0.6 * 0.05", "0.6 ENTER 0.05 *", F(3, 100)),
        ("CPP7A1", "slip: 30 hundredths", "30 / 100", "30 ENTER 100 /", F(3, 10)),
        ("CPP7B", "checkpoint: 6% of 150, typed", "9", "9", 9), ("CPP7BW", "its working", "0.06 * 150", "0.06 ENTER 150 *", F(900, 100)),
        ("CPP7B1", "slip: 60%", "0.6 * 150", "0.6 ENTER 150 *", 90),
        ("CPP7C", "checkpoint: 240 down to 150, typed", "37.5", "37.5", F(75, 2)), ("CPP7CW", "its working: 90 of 240", "90 / 240 * 100", "90 ENTER 240 / 100 *", F(9000, 240)),
        ("CPP7C1", "slip: 90 of 150", "90 / 150 * 100", "90 ENTER 150 / 100 *", 60), ("CPP7C2", "slip: the coins", "240 - 150", "240 ENTER 150 -", 90),
        ("CPP7D", "checkpoint: 8 kg at 7.5 for 3, typed", "20", "20", 20), ("CPP7DW", "its working: 2.5 each", "7.5 / 3 * 8", "7.5 ENTER 3 / 8 *", F(25 * 8, 10)),
        ("CPP7D1", "slip: 5 added", "7.5 + 5", "7.5 ENTER 5 +", F(125, 10))],
}
run("pre-algebra unit 7", EXAMPLES, ITEMS)
