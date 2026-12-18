"""Run a Python suite in CI. Missing fixtures must not turn into a green build."""
import sys
import unittest


def main(directory):
    suite = unittest.defaultTestLoader.discover(directory, pattern="test_*.py")
    if not suite.countTestCases():
        raise SystemExit(f"No tests discovered in {directory}")
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    if result.skipped:
        raise SystemExit(f"{len(result.skipped)} tests skipped in {directory}")
    if not result.wasSuccessful():
        raise SystemExit(1)


if __name__ == "__main__":
    main(sys.argv[1])
