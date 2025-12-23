# T-180 CSV schema evolution

Why?
Schema changes are inevitable; we must handle them without corrupting or blocking runs.

What needs to be done?
- Define policy for header changes and compatibility.
- Implement writer behavior for adding columns or rolling files.

How?
- Version the schema; include `schema_version` in outputs.
- On change: either create a new file or add missing columns with blanks.
- Provide tests for header creation and updates.


