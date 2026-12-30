# Goku Neo Ultra — iDrive 7 Studio source (development branch)

This branch adds an actual idv7lol **theme source** rather than a pretend MGU Store manifest.

- `goku-neo-ultra.idv7theme`: self-contained Studio document (schema v1) with embedded Goku PNG, five palettes (Carbon Noir, Solar Orange, Ultra Violet, Crimson Red, Midnight Cyan), real signal bindings for speed, gear, RPM, range, fuel and outside temperature, and a map window. No fixed/fake driving readings are substituted. The speed-dependent artwork is designed to appear only when a fresh speed reading equals zero.
- The HTML studio in the main repository is unchanged. This branch is not a Store-installable app.
- Exact target requested by owner: BMW F40 118i 2023 / iDrive 7 07/2024.30 / MGU Store 0.9.67 / renderer 0.11.6. A different cluster theme has reportedly drawn successfully; this does not verify this new theme.
- Layout uses the documented 1920 × 720 profile, which has not been verified by the upstream project on this particular car. A simple bounding-box check avoided the documented rectangular warning/gear zones and bottom strip; this is not the upstream validator or a vehicle safety test.
- Animations are disabled in this first car-format draft; the offline web preview remains animated. The Goku image and all background colours are independent of vehicle controls.
- Map window does not itself supply navigation: it requires a compatible map stream. No Flitsmeister instrument-cluster support is confirmed. No CarPlay patch is included.

## Review and next steps

Use the `idv7lol` Studio on a computer to open the self-contained theme and run the project's own validation, simulation, and compile checks. Do not copy it to a vehicle until a qualified specialist has established reliable instrument visibility, fresh signal handling and factory fallback on a representative setup. Keep the existing working cluster theme unchanged in the meantime. The source conforms to documented fields but has **not** been run through the upstream compiler or tested in a browser/vehicle.

The upstream project uses compiled `.idv7pkg` packages for USB theme import; its online theme catalog is signed, so this GitHub branch cannot simply masquerade as that catalog. A separate MGU Store app would require the upstream build/runtime and validation. No `mgu-repo.json` is published here.

## Upstream references
- https://github.com/ALMSTRA/idv7lol/blob/main/packages/theme-schema/src/theme.ts
- https://github.com/ALMSTRA/idv7lol/blob/main/packages/theme-schema/src/components.ts
- https://github.com/ALMSTRA/idv7lol/blob/main/packages/theme-schema/src/display-profiles.ts
- https://github.com/ALMSTRA/idv7lol/blob/main/docs/user/DEPLOYMENT.md
- https://github.com/ALMSTRA/idv7lol/blob/main/docs/developer/THEME_DEVELOPMENT.md

Unofficial personal fan design. Character rights remain with their holders. No BMW firmware, SDK, upstream runtime, or third-party source is redistributed by this change.
