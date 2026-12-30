// SPDX-License-Identifier: GPL-3.0-or-later
// Host-only regression test for the upstream cluster-render 0.11.6 classes.
#include "governor.h"
#include "loss_guard.h"
#include <cassert>
#include <iostream>

using namespace crs;

// This profile is an experimental parameter sweep point, not vehicle validation.
int main() {
    GovernorConfig limits;
    limits.max_bps = 3000 * 1024;
    Governor governor(limits);
    assert(governor.ceiling() == 3000 * 1024);
    for (int t = 0; t <= 180000; t += 20) {
        governor.activity(t);
        governor.tick(t);
        assert(governor.cap() <= limits.max_bps);
    }
    governor.evidence(Evidence::Removal,180000);
    assert(governor.tick(180000));
    assert(governor.cap() == 2500 * 1024);
    std::cout << "PASS: actual upload governor caps, adapts down\n";

    LossGuardConfig guard_config;
    guard_config.strikes = 1;
    for (long timing : {881,928,952}) {
        LossGuard guard(guard_config);
        guard.gone({{"idv7lol",timing,"a change on panel"}}, {}, 100000);
        // Synthetic duration: actual absence durations were not measured.
        auto verdict=guard.back(9000);
        assert(verdict.quarantined.size()==1);
        assert(guard.quarantined("idv7lol"));
        assert(!guard.quarantined("other"));
        std::cout << "PASS: sole suspect quarantined after " << timing
                  << " ms event-to-loss (mock recovery)\n";
    }

    LossGuard guard(guard_config);
    guard.gone({{"idv7lol",900,"a change on panel"},{"other",800,"a map change"}}, {}, 100000);
    auto verdict=guard.back(9000);
    assert(verdict.suspected && verdict.quarantined.empty());
    assert(!guard.quarantined("idv7lol") && !guard.quarantined("other"));
    std::cout << "PASS: ambiguous first loss does not accuse either application\n";

    guard.gone({{"idv7lol",900,"a change on panel"}}, {}, 120000);
    guard.back(9000);
    assert(guard.quarantined("idv7lol"));
    // The existing guard deliberately releases on ignition cycle.
    auto released=guard.ignition("host-only test");
    assert(released.size()==1 && !guard.quarantined("idv7lol"));
    std::cout << "PASS: existing ignition semantics intact (not permanent latch)\n";
}
