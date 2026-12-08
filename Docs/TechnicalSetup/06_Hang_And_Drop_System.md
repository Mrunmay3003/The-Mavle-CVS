# Ramp Hang & Drop Sequence

- Blueprints: `test`, `BP_HangBar`
- First `E` press: launches character, plays `h1` montage (`bEnableAutoBlendOut = false`), enters `MOVE_Flying` + `Grounded` state.
- Second `E` press: stops montage, switches to `MOVE_Falling` + `InAir`, launches forward.
