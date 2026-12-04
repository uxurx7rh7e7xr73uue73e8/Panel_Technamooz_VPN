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


class LockedMenuTests(unittest.TestCase):
    def test_news_and_card_number_are_locked(self):
        from pathlib import Path
        pages = (Path(__file__).resolve().parents[1] / "pages.py").read_text(encoding="utf-8")
        self.assertIn('nav-it nav-locked', pages)
        self.assertIn('> اخبار <', pages)
        self.assertIn('> شماره کارت <', pages)
        self.assertIn("document.querySelectorAll('.nav-it:not(.nav-locked)')", pages)

    def test_navigation_ignores_empty_page_name(self):
        from pathlib import Path
        pages = (Path(__file__).resolve().parents[1] / "pages.py").read_text(encoding="utf-8")
        self.assertIn("function navTo(name){\\n  if(!name)return;", pages)
