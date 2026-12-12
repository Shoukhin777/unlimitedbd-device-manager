# Created and owned by Shoukhin.
import unittest,tempfile,json
from pathlib import Path
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_edit(self):self.assertEqual(run(E)["lists"][0][0]["role"],"switch")
    def test_unknown(self):
        with self.assertRaises(ValueError):run({"operations":[dict(action="edit",id="x",label="",vendor="",role="")]})
    def test_persist(self):
        with tempfile.TemporaryDirectory() as d:
            db=str(Path(d)/"data.sqlite");run(E,db);self.assertEqual(run({"operations":[{"action":"list"}]},db)["lists"][0][0]["label"],"Example device")
    def test_observe_preserves_label(self):
        r=run({"operations":E["operations"][:-1]+[dict(action="observe",id="sample-a",at=200),dict(action="list")]})["lists"][0][0];self.assertEqual((r["label"],r["last_seen"]),("Example device",200))
    def test_out_of_order(self):
        r=run({"operations":E["operations"][:-1]+[dict(action="observe",id="sample-a",at=50),dict(action="list")]})["lists"][0][0];self.assertEqual((r["first_seen"],r["last_seen"]),(50,100))
    def test_transaction(self):
        with tempfile.TemporaryDirectory() as d:
            db=str(Path(d)/"data.sqlite")
            with self.assertRaises(ValueError):run({"operations":[dict(action="observe",id="x",at=1),dict(action="unknown")]},db)
            self.assertEqual(run({"operations":[dict(action="list")]},db)["lists"],[[]])
    def test_invalid_id(self):
        with self.assertRaises(ValueError):run({"operations":[dict(action="observe",id="../bad",at=1)]})
    def test_literal_label(self):
        d=json.loads(json.dumps(E));d["operations"][1]["label"]="a'b";self.assertEqual(run(d)["lists"][0][0]["label"],"a'b")
