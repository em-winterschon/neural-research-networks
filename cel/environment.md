# CEL environment - endocrine model (public)

Declared variables. The dataset is `model-data.json`, bound as a
dynamic map; field access in expressions follows the JSON structure
exactly.

## scope: single

- `state` : map - the model dataset.
  - `state.nodes` : list of maps with `id`, `kind`, `name`, `detail`.
  - `state.edges` : list of maps with `from`, `to`, `pathway`,
    `signal`.
  - `state.sim_modes` : list of maps with `id` (homeostasis, stressed,
    decoupled), `balance` (int, 0-100), `badge`, `name`, `summary`.
