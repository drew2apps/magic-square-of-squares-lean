#!/usr/bin/env python3
"""Written with Claude (an AI model) for this project (DOCS, release 0.9.0).

A text export of m4_basis_modp.pkl (written by sq_test.py, read by sq_control.py), so that nobody has to unpickle it
to read it.  The pickle is kept as the record; nothing that reads it changes.

    python3 -I -B pkl_to_json.py            # (from this folder) writes m4_basis_modp.json
    python3 -I -B pkl_to_json.py --check    # exit 1 unless m4_basis_modp.json is exactly what the pickle gives

Safety: the pickle's opcodes are listed first (pickletools, which does not execute anything); the script refuses a
pickle with any opcode that can import or call (GLOBAL, STACK_GLOBAL, REDUCE, INST, OBJ, NEWOBJ, BUILD, ...), and then
loads it with an Unpickler whose find_class refuses every class.  JSON has no tuples and no dictionaries with
non-string keys, so tuples are written as {"tuple": [...]} and dictionaries as {"dict": [[key, value], ...]}; the
script reads its own output back and checks that it equals the pickle's content.
"""
import io, json, pickle, pickletools, sys

PKL, OUT = 'm4_basis_modp.pkl', 'm4_basis_modp.json'
UNSAFE = {'GLOBAL', 'STACK_GLOBAL', 'REDUCE', 'INST', 'OBJ', 'NEWOBJ', 'NEWOBJ_EX', 'BUILD', 'EXT1', 'EXT2', 'EXT4',
          'PERSID', 'BINPERSID'}


class NoClasses(pickle.Unpickler):
    def find_class(self, module, name):
        raise pickle.UnpicklingError(f'refused: {module}.{name}')


def load(data):
    ops = {op.name for op, _arg, _pos in pickletools.genops(data)}
    if ops & UNSAFE:
        sys.exit(f'refused: the pickle uses {sorted(ops & UNSAFE)}')
    return NoClasses(io.BytesIO(data)).load()


def enc(x):
    if isinstance(x, tuple):
        return {'tuple': [enc(v) for v in x]}
    if isinstance(x, list):
        return [enc(v) for v in x]
    if isinstance(x, dict):
        return {'dict': [[enc(k), enc(v)] for k, v in x.items()]}
    if isinstance(x, (int, str)) and not isinstance(x, bool):
        return x
    raise TypeError(f'unexpected type {type(x).__name__}')


def dec(x):
    if isinstance(x, dict):
        if set(x) == {'tuple'}:
            return tuple(dec(v) for v in x['tuple'])
        if set(x) == {'dict'}:
            return {dec(k): dec(v) for k, v in x['dict']}
        raise ValueError('unexpected object')
    if isinstance(x, list):
        return [dec(v) for v in x]
    return x


def main():
    obj = load(open(PKL, 'rb').read())
    text = json.dumps({'written_by': 'Claude (an AI model) for this project (DOCS, release 0.9.0), by pkl_to_json.py from '
                       + PKL, 'content': enc(obj)}, indent=1, sort_keys=False) + '\n'
    if dec(json.loads(text)['content']) != obj:
        sys.exit('round trip failed')
    if '--check' in sys.argv:
        ok = open(OUT, encoding='utf-8').read() == text
        print(f'{OUT}:', 'equal to the pickle\'s content' if ok else 'DIFFERS'); sys.exit(0 if ok else 1)
    open(OUT, 'w', encoding='utf-8').write(text)
    print(f'wrote {OUT}: {len(obj)} entries, round trip equal')


if __name__ == '__main__':
    main()
