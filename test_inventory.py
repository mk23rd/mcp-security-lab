import unittest
from inventory import endpoint_context
class InventoryTests(unittest.TestCase):
    def test_known(self): self.assertEqual(endpoint_context('lab-01')['patch_status'],'pending')
    def test_unknown(self):
        with self.assertRaises(ValueError): endpoint_context('../secret')
    def test_copy(self):
        a=endpoint_context('lab-01'); a['patch_status']='current'
        self.assertEqual(endpoint_context('lab-01')['patch_status'],'pending')
if __name__ == '__main__': unittest.main()
