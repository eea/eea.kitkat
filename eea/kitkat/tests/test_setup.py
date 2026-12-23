"""Integration tests for eea.kitkat."""

import unittest

from plone.app.testing import TEST_USER_ID, setRoles

from eea.kitkat.tests.base import FUNCTIONAL_TESTING


class TestKitkatSetup(unittest.TestCase):
    """Test eea.kitkat installation."""

    layer = FUNCTIONAL_TESTING

    def setUp(self):
        self.portal = self.layer["portal"]
        self.request = self.layer["request"]
        setRoles(self.portal, TEST_USER_ID, ["Manager"])

    def test_product_installed(self):
        """Test that eea.kitkat is installed."""
        from Products.CMFPlone.utils import get_installer

        installer = get_installer(self.portal, self.request)
        self.assertTrue(installer.is_product_installed("eea.kitkat"))

    def test_portal_exists(self):
        """Test that portal is set up."""
        self.assertIsNotNone(self.portal)


if __name__ == "__main__":
    unittest.main()
