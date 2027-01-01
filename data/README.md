# Data directory

- `module_C/noisy_addresses.csv`: sample noisy customer addresses. Keep the header `address` because Module C reads this column.
- `customers.csv`: currently an empty placeholder; no schema is assumed by the current code.
- `instances/`: reserved for saved generated instances. Current shared generators create data in memory, so this folder may remain empty until a module needs persistent instances.
