from django.test import TestCase
from django.urls import reverse
from unittest.mock import patch
from .services import _local_match

class MatchingTests(TestCase):
    def test_home_page_loads(self):
        response = self.client.get(reverse("index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "岗位与简历智能匹配")

    def test_post_returns_labeled_demo_result(self):
        with patch("jobmatch.views.match_resume", return_value={"score": 50, "summary": "测试结果", "strengths": ["Python"], "gaps": [], "source": "local-demo"}):
            response = self.client.post(reverse("index"), {"job": "Python工程师", "resume": "Python开发经验"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "测试结果")
        self.assertContains(response, "演示模式")

    def test_local_match_is_bounded(self):
        result = _local_match("Python 数据分析", "Python 数据分析")
        self.assertGreaterEqual(result["score"], 0)
        self.assertLessEqual(result["score"], 100)
        self.assertEqual(result["source"], "local-demo")
