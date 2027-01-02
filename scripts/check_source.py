"""Verify pinned originals in memory. No network, generation or CAD tools."""
import ast
import hashlib
import json
from collections import Counter
from decimal import Decimal
from pathlib import Path
import sys

from schgen.sexp import atom, find_all, parse, tokenize

ROOT = Path(__file__).resolve().parents[1]
CONTRACT = json.loads((ROOT / 'contracts/interface.json').read_bytes())
BOARD = 'boards/board-p15/board-p15-draft.kicad_pcb'
SHEET = 'boards/board-p15/board-p15.kicad_sch'


def require(ok, message):
    if not ok:
        raise ValueError(message)


def values(node, key):
    child, = find_all(node, key)
    return [atom(item) for item in child[1:]]


def reference(node):
    ref, = [atom(prop[2]) for prop in find_all(node, 'property')
            if atom(prop[1]) == 'Reference']
    return ref


def check_board(board, spec):
    counts = CONTRACT['counts']
    for key in ('footprint', 'segment', 'via', 'zone'):
        require(len(find_all(board, key)) == counts[key + 's'], key)
    mounts = CONTRACT['mounts']
    placements = json.loads((ROOT / 'contracts/placements.json').read_bytes())
    parts = find_all(board, 'footprint')
    require(Counter(map(reference, parts)) ==
            Counter(set(spec['COMPONENTS']) | set(mounts)), 'board references')
    expected = {pin: net for net, pins in spec['NETS'].items() for pin in pins}
    nc = set(spec['NO_CONNECT'])
    seen = Counter()
    pad_ids = set()
    for part in parts:
        ref = reference(part)
        pads = find_all(part, 'pad')
        at = list(map(Decimal, values(part, 'at')))
        if ref in placements:
            pose = placements[ref]
            require(values(part, 'uuid') == [pose['uuid']] and
                    values(part, 'layer') == [pose['layer']] and
                    at[:2] == list(map(Decimal, pose['xy_mm'])) and
                    (at[2:] or [Decimal(0)]) == [Decimal(pose['degrees'])], 'placement')
        if ref in mounts:
            hole, = pads
            require(at[:2] == list(map(Decimal, map(str, mounts[ref]))), 'mount position')
            require(values(hole, 'drill') == [str(CONTRACT['mountDiameter'])], 'drill')
        if ref == 'JOUT1':
            header = CONTRACT['JOUT1']
            require(values(part, 'layer') == [header['layer']], 'header side')
            require(at[:2] == [Decimal(str(x)) for x in header['at']] and
                    (at[2:] or [Decimal(0)]) == [header['degrees']], 'header pose')
        for pad in pads:
            uid, = values(pad, 'uuid')
            require(uid not in pad_ids, 'duplicate physical pad')
            pad_ids.add(uid)
            number = atom(pad[1])
            if ref in mounts:
                require(not number and not find_all(pad, 'net'), 'mechanical pad')
                continue
            key = f'{ref}.{number}'
            seen[key] += 1
            net, = values(pad, 'net')
            if key in nc:
                require(net.startswith(f'unconnected-({ref}-') and
                        net.endswith(f'Pad{number})'), 'NC')
            else:
                require(net == expected.get(key), 'pad net')
            if ref == 'JOUT1':
                index = int(number) - 1
                x, y = map(Decimal, values(pad, 'at')[:2])
                first_x, first_y = map(Decimal, map(str, header['pin1']))
                require(x + at[0] == first_x + index * Decimal(str(header['pitchX']))
                        and y + at[1] == first_y and net == header['pins'][index],
                        'header order')
    require(len(pad_ids) == counts['pads'], 'pad count')
    want = Counter(set(expected) | nc)
    want['J1.0'] = 4
    require(seen == want, 'pad occurrences')


def verify(raw_board, raw_sheet):
    for name, data in ((BOARD, raw_board), (SHEET, raw_sheet)):
        row, = [r for r in CONTRACT['files'] if r['source'] == name]
        require(hashlib.sha256(data).hexdigest() == row['sha256'], 'revision mismatch')
    source = (ROOT / 'scripts/schgen/board_p15_spec.py').read_bytes()
    spec = {n.targets[0].id: ast.literal_eval(n.value)
            for n in ast.parse(source).body if isinstance(n, ast.Assign)}
    sheet = parse(tokenize(raw_sheet.decode()))
    symbols = find_all(sheet, 'symbol')
    require(values(sheet, 'uuid') == ['f6f4af03-bf70-5ada-8d57-b6e0df01d502'], 'root')
    require(len(symbols) == CONTRACT['counts']['symbols'] and
            Counter(map(reference, symbols)) == Counter(spec['COMPONENTS'].keys()), 'symbols')
    check_board(parse(tokenize(raw_board.decode())), spec)


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit('Expected PCB and schematic file arguments, in that order')
    verify(*(Path(path).read_bytes() for path in sys.argv[1:]))
    print('Pinned source identity, references and board interface passed')
