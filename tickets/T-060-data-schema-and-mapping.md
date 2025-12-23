# T-060 Data schema and mapping

Why?
The schema will be provided in the config; we only need to map extracted fields to the configured header order and write them consistently.

What needs to be done?
- Read the schema from config (field names and order).
- Map extracted values to those fields; handle missing values as empty strings.
- Keep types simple (strings) unless config specifies transforms.

How?
- Config example:
  - `schema.fields: ["url","title","price","currency","timestamp"]`
- Writer uses this order as the CSV header.
- Optional simple transforms (e.g., trim, regex) can be defined per field in config.


