import unittest

from main import config_display_name


class BrandingTests(unittest.TestCase):
    def test_premium_plan_uses_premium_remark(self):
        name = config_display_name({"label": "Customer One", "plan": "premium"}, "vless-ws")
        self.assertIn("POMP NET MOHAMMAD • PREMIUM", name)
        self.assertIn("VLESS WS", name)

    def test_vip_plan_uses_vip_remark(self):
        name = config_display_name({"label": "Customer Two", "plan": "vip"}, "trojan-ws")
        self.assertIn("POMP NET MOHAMMAD • VIP", name)
        self.assertIn("TROJAN WS", name)

    def test_legacy_premium_label_is_recognized(self):
        name = config_display_name({"label": "طلایی Customer"})
        self.assertIn("PREMIUM", name)


if __name__ == "__main__":
    unittest.main()
