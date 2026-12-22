import unittest
from soc_ir.models import Event
from soc_ir.detections import run_detections

class DetectionTests(unittest.TestCase):
    def test_brute_force_followed_by_success(self):
        events = [
            Event("2026-12-01T10:00:00Z", "authentication", user="analyst", src_ip="198.51.100.10", action="failure")
            for _ in range(5)
        ]
        events.append(Event("2026-12-01T10:05:00Z", "authentication", user="analyst", src_ip="198.51.100.10", action="success"))
        alerts = run_detections(events)
        self.assertTrue(any("failed logons" in a.title for a in alerts))

    def test_suspicious_powershell(self):
        event = Event("2026-12-01T10:00:00Z", "process", host="WS-01", user="user1",
                      process="powershell.exe", command_line="powershell.exe -EncodedCommand AAAA")
        alerts = run_detections([event])
        self.assertTrue(any("PowerShell" in a.title for a in alerts))

if __name__ == "__main__":
    unittest.main()
