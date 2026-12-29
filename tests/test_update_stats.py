import datetime as D
import sys
import unittest
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import update_stats as s
class Tests(unittest.TestCase):
    def test_streak_and_gap(self):
        d=D.date(2026,1,1)
        days=[(d+D.timedelta(days=i),n) for i,n in enumerate([1,1,0,2,3,0])]
        live,best=s.streaks(days);self.assertEqual(len(live),2);self.assertEqual(len(best),2)
        self.assertEqual(len(s.streaks([(d,1),(d+D.timedelta(days=3),1)])[1]),1)
    def test_all_svgs(self):
        d=D.date(2025,12,30)
        days=[(d+D.timedelta(days=i), i%6) for i in range(365)]
        data=({"public repos":30,"stars received":8},sum(n for _,n in days),days,{"commits":30,"PRs":3,"issues":2,"PR reviews":1,"repositories created":4},Counter({"Python":125,"C++":40}),[("repo<&",2,1)])
        cards=s.render(data)
        self.assertEqual(len(cards),8)
        self.assertIn('viewBox="0 0 360 772"',cards["dashboard-mobile.svg"])
        self.assertIn("## Contribution activity",s.metrics_markdown(data,"29 Dec 2026"))
        self.assertIn("## Top repositories",s.metrics_markdown(data,"29 Dec 2026"))
        self.assertIn("Engineering activity",cards["dashboard.svg"])
        self.assertIn("Contribution calendar",cards["dashboard.svg"])
        self.assertIn("Language distribution",cards["dashboard.svg"])
        for name,svg in cards.items():
            self.assertNotIn("NaN",svg)
            ET.fromstring(svg)
        ET.fromstring(s.streak_svg(data[1],days))
        self.assertIn("repo&lt;&amp;",cards["top-repositories.svg"])
    def test_empty_languages(self):
        ET.fromstring(s.languages_svg(Counter()))
    def test_incomplete_search(self):
        with patch.object(s,"request",return_value={"incomplete_results":True,"total_count":99}):
            with self.assertRaises(RuntimeError): s.public_search("is:pr")
    def test_public_search(self):
        with patch.object(s,"request",return_value={"incomplete_results":False,"total_count":7}) as p:
            self.assertEqual(s.public_search("is:pr","author:zimiDev"),7)
            self.assertIn("is%3Apublic",p.call_args.args[0])
    def test_all_zero_activity(self):
        d=D.date(2026,1,1);days=[(d+D.timedelta(days=i),0) for i in range(365)]
        ET.fromstring(s.heatmap(days));ET.fromstring(s.monthly(days))
if __name__=="__main__":unittest.main()
