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

The reserved documentation origin is `https://zudo-pd-board15.zudolab.dev`. Production deployment is disabled pending reviewed activation.

## Local documentation checks

Use Node 26.15.1 and pnpm 11.5.2.

```sh
pnpm install --frozen-lockfile --strict-peer-dependencies
pnpm check
pnpm build
pnpm check:links
node --test scripts/deployment.test.mjs
export GITHUB_SHA="$(git rev-parse HEAD)"
echo "$GITHUB_SHA" > doc/dist/revision.txt
pnpm exec cf deploy ./doc/dist --dry-run --no-provision
node scripts/verify-site.mjs
```

These checks cover local documentation only. Circuit validation and publication review remain separate.

## Documentation deployment

Pull requests and main pushes validate the public build without Cloudflare credentials. Main pushes archive the checked site. Once enabled, the production job verifies the archive checksum, compares every prebuilt asset with the archive contents, checks the current main revision and publishes to `zudo-pd-board15-docs`. Only the publish step reads `CLOUDFLARE_ACCOUNT_ID` and `CLOUDFLARE_API_TOKEN` from `zudo-pd-board15-docs-production`. The custom domain must already be bound. CI never provisions DNS.

Before removing the production guard, confirm the protected environment, domain, Worker identity and API metadata with the operator. A placeholder without a known revision fails closed. Review its exact deployment and version IDs and handle the initial transition in the activation PR. Never override a conflict or traffic split. After publication, CI checks the homepage, project page, assets, missing-page response and `/revision.txt` against the checked files. For rollback, coordinate restoration of the previous verified Worker version with the operator and reconcile remote state before resuming.

## Template provenance

The documentation host adapts the [default template](https://github.com/Takazudo/zudo-circuit-doc/tree/1a1fa15921cb7e6af1da392a58ef82775b356af1/packages/create-zudo-circuit-doc/templates/default). Its MIT notice is preserved in [LICENSE.template](LICENSE.template). This notice covers the template materials only.
