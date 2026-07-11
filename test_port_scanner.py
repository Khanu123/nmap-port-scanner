import unittest

from port_scanner import validate_target


class PortScannerTests(unittest.TestCase):
    def test_validate_target_accepts_domain_and_ip(self):
        self.assertEqual(validate_target("scanme.nmap.org"), "scanme.nmap.org")
        self.assertEqual(validate_target("127.0.0.1"), "127.0.0.1")

    def test_validate_target_rejects_shell_characters(self):
        with self.assertRaises(ValueError):
            validate_target("127.0.0.1; whoami")


if __name__ == "__main__":
    unittest.main()
