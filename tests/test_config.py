import unittest

from data_lab.config import GeneratorConfig


class GeneratorConfigTests(unittest.TestCase):
    def test_default_config_is_deterministic(self) -> None:
        config = GeneratorConfig()

        self.assertEqual(config.seed, 42)
        self.assertEqual(config.record_count, 100)
        self.assertLessEqual(0.0, config.duplicate_rate)
        self.assertLessEqual(config.duplicate_rate, 1.0)


if __name__ == "__main__":
    unittest.main()
