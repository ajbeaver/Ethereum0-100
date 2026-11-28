"""Publication-boundary regression tests; no student directories or network access."""
import importlib.util
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SPEC = importlib.util.spec_from_file_location('course_checks', Path(__file__).resolve().parents[1] / 'scripts/check_course.py')
CHECKS = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECKS)

class PublicationBoundaryTests(unittest.TestCase):
    def test_existing_but_ignored_student_file_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            approved = root / 'lesson.md'
            private = root / 'lesson01-answers.md'
            approved.write_text('Public instruction')
            private.write_text('Private learner response')
            with patch.object(CHECKS, 'ROOT', root):
                errors = []
                CHECKS.validate_public_path('lesson.md', {approved}, errors)
                self.assertEqual(errors, [])
                CHECKS.validate_public_path('lesson01-answers.md', {approved}, errors)
                self.assertIn('not a public allowlisted source', errors[0])

    def test_absolute_traversal_and_symlink_escape_are_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            parent = Path(directory).resolve()
            root = parent / 'repo'
            root.mkdir()
            outside = parent / 'outside.md'
            outside.write_text('Outside repository')
            link = root / 'link.md'
            link.symlink_to(outside)
            with patch.object(CHECKS, 'ROOT', root):
                for path in ('../outside.md', str(outside), 'link.md'):
                    with self.subTest(path=path):
                        errors = []
                        CHECKS.validate_public_path(path, {outside}, errors)
                        self.assertIn('escapes repository', errors[0])

if __name__ == '__main__':
    unittest.main()
