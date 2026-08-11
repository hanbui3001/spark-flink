import importlib
import unittest


class ExampleImportTests(unittest.TestCase):
    def test_engine_examples_do_not_require_optional_packages_on_import(self) -> None:
        modules = (
            "examples.pyspark.offline_profile",
            "examples.pyspark.streaming_window",
            "examples.pyflink.offline_profile",
            "examples.pyflink.streaming_window",
        )

        for module in modules:
            with self.subTest(module=module):
                imported = importlib.import_module(module)
                self.assertTrue(callable(imported.main))

    def test_pyflink_examples_declare_iso_8601_timestamp_format(self) -> None:
        modules = (
            "examples.pyflink.offline_profile",
            "examples.pyflink.streaming_window",
        )

        for module in modules:
            with self.subTest(module=module):
                imported = importlib.import_module(module)
                self.assertEqual(imported.JSON_TIMESTAMP_STANDARD, "ISO-8601")

    def test_pyflink_offline_profile_covers_shared_metrics(self) -> None:
        imported = importlib.import_module("examples.pyflink.offline_profile")
        queries = "\n".join(imported.PROFILE_QUERIES)

        self.assertIn("input_record_count", queries)
        self.assertIn("entity_cardinality", queries)
        self.assertIn("duplicate_record_count", queries)
        self.assertIn("record_count", queries)
        self.assertIn("occurrence_count - 1", queries)


if __name__ == "__main__":
    unittest.main()
