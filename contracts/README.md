# Board15 r1 interface

Run `python3 -B -m unittest discover -s tests` at the repository root with Python 3.12. No generator, source checkout or credentials are needed.

The interface records the historical 15 V design target. JOUT1 pins 1–6 run from pin 1 toward +X on the front of the PCB. The two supply pins and two ground pins are intentional. Board B J5 and Board L J2 are historical mates. Consumers must independently verify their mating orientation, assembly transform, variant and revision before reuse.

The source revision and file hashes refer to the original repository. The draft PCB and the unsuffixed schematic belong together. Both project settings point to the same sheet. The specification retains the historical project seed. Target hashes cover only the files present here. Pin the integrated Board15 commit and the exact contract digest together.

The tests compare logical assignments with the specification and check the frozen metadata and included files. The four J1.0 occurrences and board coordinates are historical PCB observations. The checks cannot independently reconstruct them without the PCB. The schematic, PCB, 18 symbol definitions and ten required footprint files remain outside this transfer. The 40-byte image and decode are historical references only. Programming, hardware acceptance, assembly, renderer compatibility and manufacturing remain unverified.
