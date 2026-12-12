"""Automated tests for the synthetic DSP reference implementation."""

import unittest

from signal_processing import process_signal


class TestSignalProcessing(unittest.TestCase):
    def test_passband_component_is_preserved(self) -> None:
        _, _, _, pass_amplitude, _ = process_signal()
        self.assertGreaterEqual(pass_amplitude, 0.48)
        self.assertLessEqual(pass_amplitude, 0.52)

    def test_stopband_component_is_attenuated(self) -> None:
        _, _, _, _, stop_amplitude = process_signal()
        self.assertLessEqual(stop_amplitude, 0.01)


if __name__ == "__main__":
    unittest.main(verbosity=2)
