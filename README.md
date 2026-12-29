# USB-PD Board 15 V

This board is designed for a 15 V USB-PD input. The 40-byte controller image belongs to the historical source and is absent from this checkout.

This repository contains the board specification, schematic-generation helpers and two pogo-pad footprints. The required symbol library is absent, so the schematic cannot yet be rebuilt from this checkout.

The schematic, PCB and production package are also absent. Hardware verification and release remain pending.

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
