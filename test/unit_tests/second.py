import os
import subprocess
import unittest

class TestCase(unittest.TestCase):
    def test_all(self):
        runner = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),
            'bin',
            'run_with_exit_code'
        )

        cp = subprocess.run([runner, '--time', '10', '--exit', '1'])
        self.assertEqual(cp.returncode, 0)

if __name__ == '__main__':
    unittest.main()
