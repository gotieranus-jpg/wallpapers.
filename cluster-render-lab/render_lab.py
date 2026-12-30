"""Offline-only experiment: bounded uploads, latest-value priority, fail-closed.
No BMW libraries, sockets, device access or installation. Synthetic timings.
"""
from dataclasses import dataclass, field
import unittest

@dataclass
class RenderLab:
    # Illustrative starting point, NOT a validated vehicle setting.
    bytes_per_second: int = 2_000 * 1024
    frame_ms: int = 20
    active: bool = False
    latched: bool = False
    ready: bool = False
    background_bytes: int = 0
    values: dict = field(default_factory=dict)
    sent_values: dict = field(default_factory=dict)
    last_ms: int = -1
    sent_bytes: int = 0

    def begin(self, *, parked: bool, display_healthy: bool, factory_visible: bool,
              asset_bytes: int):
        if self.latched or not (parked and display_healthy and factory_visible):
            return False
        if asset_bytes < 0:
            raise ValueError("invalid asset size")
        self.active = True
        self.ready = False
        self.background_bytes = asset_bytes
        self.values.clear()
        self.sent_values.clear()
        self.last_ms = -1
        self.sent_bytes = 0
        return True

    def update(self, key: str, value: str, at_ms: int):
        if self.active and not self.latched:
            size = len(key.encode()) + len(value.encode()) + 32
            if size > 1024:
                raise ValueError("mock gauge message too big")
            self.values[key] = (value, at_ms, size)

    def trip(self):
        self.latched = True
        self.active = self.ready = False
        self.background_bytes = 0
        self.values.clear()
        self.sent_values.clear()

    def tick(self, at_ms: int, *, display_healthy: bool = True,
             warnings_visible: bool = True, data_fresh: bool = True):
        # A fault beats every upload and never gets automatically retried.
        if not (display_healthy and warnings_visible and data_fresh):
            self.trip()
        if not self.active or self.latched:
            return 0
        if self.last_ms >= 0 and at_ms - self.last_ms < self.frame_ms:
            return 0
        self.last_ms = at_ms
        budget = self.bytes_per_second * self.frame_ms // 1000
        sent = 0
        # Coalesce pending gauge changes; latest values take precedence over assets.
        for key, (value, timestamp, size) in list(self.values.items()):
            if timestamp > at_ms:
                continue
            if size > budget - sent:
                break
            self.sent_values[key] = (value, at_ms - timestamp)
            del self.values[key]
            sent += size
        # No accumulation / catch-up burst after a scheduling pause.
        asset = min(self.background_bytes, budget - sent)
        self.background_bytes -= asset
        sent += asset
        self.sent_bytes += sent
        # This Boolean represents mock readiness only, not a real display.
        self.ready = self.background_bytes == 0
        return sent

class Tests(unittest.TestCase):
    def begin(self):
        a = RenderLab()
        self.assertTrue(a.begin(parked=True, display_healthy=True, factory_visible=True,
                                asset_bytes=2_000_000))
        return a

    def test_budget_and_no_catchup(self):
        a = self.begin()
        self.assertLessEqual(a.tick(0), 40960)
        self.assertEqual(a.tick(1), 0)
        self.assertLessEqual(a.tick(5000), 40960)

    def test_latest_value_priority(self):
        a = self.begin()
        a.tick(0)
        a.update("speed", "40", 3)
        a.update("speed", "41", 9)
        a.tick(20)
        self.assertEqual(a.sent_values["speed"], ("41", 11))
        self.assertFalse(a.ready)

    def test_observed_fault_replay(self):
        for loss in (881, 928, 952):
            a = self.begin()
            for at in range(0, loss, 20):
                a.tick(at)
            self.assertEqual(a.tick(loss, display_healthy=False), 0)
            self.assertTrue(a.latched)
            self.assertFalse(a.ready)
            self.assertFalse(a.begin(parked=True, display_healthy=True,
                                     factory_visible=True, asset_bytes=1))
            self.assertEqual(a.tick(loss+1000), 0)

    def test_warnings_and_stale_data(self):
        for field in ("warnings_visible", "data_fresh"):
            a = self.begin()
            self.assertEqual(a.tick(0, **{field: False}), 0)
            self.assertTrue(a.latched)

    def test_preconditions(self):
        for field in ("parked", "display_healthy", "factory_visible"):
            a=RenderLab()
            conditions=dict(parked=True, display_healthy=True, factory_visible=True)
            conditions[field]=False
            self.assertFalse(a.begin(**conditions, asset_bytes=1))

    def test_healthy_synthetic_trace(self):
        a = self.begin()
        for now in range(0, 1000, 20):
            a.update("speed", str(now), now)
            self.assertLessEqual(a.tick(now),40960)
            self.assertEqual(a.sent_values["speed"][1],0)
        self.assertTrue(a.ready)
        self.assertFalse(a.latched)

if __name__ == "__main__":
    unittest.main(verbosity=2)
