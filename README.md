# UnlimitedBD Device Manager

Created and owned by Shoukhin.

Maintain a persistent local SQLite equipment inventory with operator-editable labels, vendor and role, and timestamped discovery reconciliation.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Use a new local database path. Repeating the example updates the same synthetic device without duplicating it.

```sh
python tool.py example.json --db inventory.sqlite
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Local SQLite path selected by the operator and JSON operations for observations, edits and listing.

Output: Persistent inventory of symbolic device IDs, first/last seen and operator labels.

Limitations: No network discovery, MAC collection, access changes or remote control. Observations come from authorized external collectors. Single local database; no distributed coordination.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#DeviceInventory #Sqlite #Netops #AssetManagement #NetworkMonitoring #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
