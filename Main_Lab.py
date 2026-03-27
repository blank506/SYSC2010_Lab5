import unittest
from Lab5_Classes import Numbers, ECG


# ----------------------
# Test Numbers Class
# ----------------------
class TestNumbers(unittest.TestCase):

    def setUp(self):
        self.num = Numbers()

    # 4.1 Factorial
    def test_factorial(self):
        self.assertEqual(self.num.factorial(5), 120)
        self.assertEqual(self.num.factorial(0), 1)

    def test_factorial_negative(self):
        with self.assertRaises(ValueError):
            self.num.factorial(-1)

    # 4.2 Add/Subtract
    def test_sum_changes(self):
        self.num.addToSum(10)
        self.assertEqual(self.num.sum, 10)

        self.num.subtractFromSum(3)
        self.assertEqual(self.num.sum, 7)

    # 4.3 stringOfNumber
    def test_stringOfNumber_valid(self):
        self.assertEqual(self.num.stringOfNumber(3), "three")

    def test_stringOfNumber_invalid(self):
        with self.assertRaises(TypeError):
            self.num.stringOfNumber(3.5)

        with self.assertRaises(ValueError):
            self.num.stringOfNumber(15)


# ----------------------
# Test ECG Class
# ----------------------
class TestECG(unittest.TestCase):

    def setUp(self):
        self.ecg = ECG()
        self.signal = [0.1, 0.2, 1.2, 0.3, 0.1, 1.5, 0.2]

    # 5.1 detect_peaks
    def test_detect_peaks(self):
        peaks = self.ecg.detect_peaks(self.signal, 0.5)
        self.assertEqual(peaks, [2, 5])

        # No peaks case
        peaks = self.ecg.detect_peaks([0.1, 0.2, 0.3], 1)
        self.assertEqual(peaks, [])

    # 5.2 remove_baseline
    def test_remove_baseline(self):
        result = self.ecg.remove_baseline(self.signal)

        # Mean should be close to 0
        avg = sum(result) / len(result)
        self.assertAlmostEqual(avg, 0, places=5)

        with self.assertRaises(ValueError):
            self.ecg.remove_baseline([])

    # 5.3 normalize
    def test_normalize(self):
        result = self.ecg.normalize(self.signal)

        # Max should be 1
        self.assertAlmostEqual(max(result), 1)

        # Zero signal case
        self.assertEqual(self.ecg.normalize([0, 0, 0]), [0, 0, 0])

    # 6.1 count_peaks
    def test_count_peaks(self):
        count = self.ecg.count_peaks(self.signal, 0.5)
        self.assertEqual(count, 2)

    # 6.2 rr_intervals
    def test_rr_intervals(self):
        peaks = [2, 5]
        intervals = self.ecg.rr_intervals(peaks, fs=1)
        self.assertEqual(intervals, [3.0])

    # 6.3 is_signal_valid
    def test_is_signal_valid(self):
        self.assertTrue(self.ecg.is_signal_valid(self.signal))
        self.assertFalse(self.ecg.is_signal_valid([]))
        self.assertFalse(self.ecg.is_signal_valid("not a list"))
        self.assertFalse(self.ecg.is_signal_valid([1, 2, "a"]))

    # 7 heart_rate
    def test_heart_rate(self):
        peaks = [2, 5]
        hr = self.ecg.heart_rate(peaks, fs=1)
        self.assertEqual(hr, 20.0)

        with self.assertRaises(ValueError):
            self.ecg.heart_rate([2], fs=1)


# Run tests
if __name__ == "__main__":
    unittest.main()