# Board15 r1 interface

Run `python3 -B -m unittest discover -s tests` at the repository root with Python 3.12. No generator, source checkout or credentials are needed.

The interface records the historical 15 V design target. JOUT1 pins 1–6 run from pin 1 toward +X on the front of the PCB. The two supply pins and two ground pins are intentional. Board B J5 and Board L J2 are historical mates. Consumers must independently verify their mating orientation, assembly transform, variant and revision before reuse.

The source revision and file hashes refer to the original repository. The draft PCB and the unsuffixed schematic belong together. Both project settings point to the same sheet. The specification retains the historical project seed. Target hashes cover only the files present here. Pin the integrated Board15 commit and the exact contract digest together.

The tests compare logical assignments with the specification and check the frozen metadata and included files. The four J1.0 occurrences and board coordinates are historical PCB observations. The checks cannot independently reconstruct them without the PCB. The schematic, PCB, 18 symbol definitions and ten required footprint files remain outside this transfer. The 40-byte image and decode are historical references only. Programming, hardware acceptance, assembly, renderer compatibility and manufacturing remain unverified.

## Optional original-source check

After the offline tests, holders of the exact pinned originals can run the following from the repository root with Python 3.12. Set `PCB` and `SHEET` to the two authorized input files outside this checkout. Keep them out of Git and CI.

```sh
python3 -B scripts/check_source.py "$PCB" "$SHEET"
```

The command checks both hashes before parsing. It compares placed schematic references and the sheet root, board counts, physical pad UUID uniqueness, net assignments against the specification, NC labels, mounting positions and drill diameters, and the front header pose and pin order. It reads no external libraries and writes no output files. It does not derive a schematic netlist, validate copper continuity or establish redistribution rights.

## Placement subset

`placements.json` records seven Board15-specific placements supported by the [project layout script](https://github.com/Takazudo/zudo-pd/blob/f700caa21759c2ef99a6296e100664f996eb4b43/scripts/pcb/board-p15/build-draft.py#L126-L227). Coordinates, angles and footprint instance UUIDs come from the pinned draft PCB in the interface coordinate frame. Decimal strings preserve the recorded values, including R22 Y at 33.049999 mm where the script specifies 33.05 mm. The optional check compares these fields directly.

The other 25 placements are inherited and await provenance review. No footprint drawings, pad definitions, models or routing are included. This subset cannot render a complete board.
