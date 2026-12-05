import unittest,main
class Tests(unittest.TestCase):
 def test_unpinned(self): self.assertEqual(main.audit('- uses: acme/action@main')[0][1],'unpinned-action')
 def test_sha_pin(self): self.assertEqual(main.audit('- uses: acme/action@0123456789abcdef0123456789abcdef01234567'),[])
