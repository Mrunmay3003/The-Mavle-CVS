# Indoor Walk-Only Zone

- Uses `IsInsideHouse` boolean on `ALS_Base_CharacterBP`.
- `UpdateCharacterMovement` selects `Walking` when `IsInsideHouse == true`, otherwise `GetAllowedGait`.
- Preserves `DesiredGait` so holding Shift auto-resumes sprint on exit.
