# USB-PD Board 15 V

This board is designed for a 15 V USB-PD input. The checkout contains partial design source. It lacks the symbol library `symbols/zudo-pd.kicad_sym` required to rebuild the schematic.

## Included files

- `boards/zudo-pd-board15/` contains the main KiCad project settings (`zudo-pd-board15.kicad_pro`) and separate draft settings (`zudo-pd-board15-draft.kicad_pro`). Both point to the same missing schematic, `zudo-pd-board15.kicad_sch`.
- `scripts/schgen/` contains the board specification (`board_p15_spec.py`), schematic generator (`gen_schematic.py`) and helpers (`schgen_core.py` and `sexp.py`).
- Both KiCad library tables in `boards/zudo-pd-board15/` use project-relative paths. `sym-lib-table` points to the missing symbol library.
- `fp-lib-table` points to `footprints/kicad/zudo-power.pretty/`. This partial library contains only two pogo-pad footprints with 2.54 mm pitch, one with four pads and one with eight.

## Verification limits

Static checks compared file hashes and confirmed that only the project filenames, sheet references and display names changed in the two settings files. Neither project was opened in KiCad for this review.

This checkout includes no generated schematic, PCB layout or production package. The historical source includes a 40-byte controller image that is absent here. Hardware verification, assembly readiness and release remain unconfirmed.

[Historical source revision](https://github.com/Takazudo/zudo-pd/tree/f700caa21759c2ef99a6296e100664f996eb4b43) · [Repository](https://github.com/Takazudo/zudo-pd-board15)

The reserved documentation origin is `https://zudo-pd-board15.zudolab.dev`. This tree has no deployment workflow.

## Local documentation checks

Use Node 26.15.1 and pnpm 11.5.2.

```sh
pnpm install --frozen-lockfile --strict-peer-dependencies
pnpm check
pnpm build
pnpm check:links
```

These checks cover local documentation only. Circuit validation and publication review remain separate.

## Template provenance

The documentation host adapts the [default template](https://github.com/Takazudo/zudo-circuit-doc/tree/1a1fa15921cb7e6af1da392a58ef82775b356af1/packages/create-zudo-circuit-doc/templates/default). Its MIT notice is preserved in [LICENSE.template](LICENSE.template). This notice covers the template materials only.
