import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / 'src' / 'index.html'
OUT = ROOT / 'powerbi' / 'attrition_page_measure.txt'
CHUNK_SIZE = 8000


def check_inline_refs(html: str) -> list[str]:
    """Return any non-inline local src/href references inside HTML tags."""
    refs = re.findall(
        r'''<(?:script|link|img|iframe|audio|video|source|embed|object)\b[^>]*?\b(?:src|href)\s*=\s*['"]([^'"]+)['"]''',
        html,
        flags=re.I,
    )
    local_refs = []
    for ref in refs:
        low = ref.strip().lower()
        if not (low.startswith('http://') or low.startswith('https://') or low.startswith('data:') or low.startswith('blob:') or low.startswith('#')):
            local_refs.append(ref)
    return local_refs


def split_escaped_dax(escaped: str, chunk_size: int = CHUNK_SIZE) -> list[str]:
    """Split DAX-escaped text into ~chunk_size chunks without breaking a "" pair."""
    if not escaped:
        return ['']
    chunks = []
    pos = 0
    n = len(escaped)
    while pos < n:
        end = min(n, pos + chunk_size)
        if end < n:
            nl = escaped.rfind('\n', max(pos + 1, end - 500), end)
            if nl != -1:
                end = nl + 1
            else:
                # Count trailing '"' immediately before end; an odd run means
                # we landed between the two quotes of an escaped "" pair.
                q = 0
                idx = end - 1
                while idx >= pos and escaped[idx] == '"':
                    q += 1
                    idx -= 1
                if q % 2 == 1:
                    if end - 1 > pos:
                        end -= 1
                    else:
                        end += 1
        chunks.append(escaped[pos:end])
        pos = end
    return chunks


def parse_dax_chunks(measure_text: str) -> list[str]:
    """Parse DAX string literals back out of the generated measure text."""
    header = 'Attrition Page ='
    if not measure_text.startswith(header):
        raise ValueError(f'Missing measure header "{header}"')
    body = measure_text[len(header):]
    chunks = []
    i = 0
    n = len(body)
    expect_first = True

    while i < n:
        while i < n and body[i] in ' \t\r\n':
            i += 1
        if i >= n:
            break
        if not expect_first:
            if body[i] != '&':
                raise ValueError(f'Expected "&" at offset {i}, found {body[i]!r}')
            i += 1
            while i < n and body[i] in ' \t\r\n':
                i += 1
        expect_first = False

        if i >= n or body[i] != '"':
            raise ValueError(f'Expected opening quote at offset {i}')
        i += 1
        buf = []
        closed = False
        while i < n:
            if body[i] == '"':
                if i + 1 < n and body[i + 1] == '"':
                    buf.append('"')
                    i += 2
                else:
                    i += 1
                    closed = True
                    break
            else:
                buf.append(body[i])
                i += 1
        if not closed:
            raise ValueError('Unterminated DAX string literal in output file')
        chunks.append(''.join(buf))
    return chunks


def main() -> int:
    if not SRC.exists():
        print(f'ERROR: Source file not found: {SRC}')
        return 1

    with SRC.open('r', encoding='utf-8', newline='') as f:
        raw_html = f.read()

    local_refs = check_inline_refs(raw_html)
    if local_refs:
        print(f'WARNING: Found local file references: {local_refs}')

    escaped = raw_html.replace('"', '""')
    chunks = split_escaped_dax(escaped, CHUNK_SIZE)

    lines = ['Attrition Page =']
    lines.append(f'"{chunks[0]}"')
    for ch in chunks[1:]:
        lines.append(f'& "{ch}"')
    dax_output = '\n'.join(lines) + '\n'

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open('w', encoding='utf-8', newline='') as f:
        f.write(dax_output)

    with OUT.open('r', encoding='utf-8', newline='') as f:
        written_text = f.read()

    try:
        parsed_chunks = parse_dax_chunks(written_text)
    except Exception as exc:
        print(f'ERROR parsing generated measure: {exc}')
        return 1

    reconstructed = ''.join(parsed_chunks)
    if reconstructed == raw_html:
        print('OK')
    else:
        diff_pos = next(
            (idx for idx, (a, b) in enumerate(zip(raw_html, reconstructed)) if a != b),
            min(len(raw_html), len(reconstructed)),
        )
        print(
            f'MISMATCH: original={len(raw_html)} chars, reconstructed={len(reconstructed)} chars, '
            f'first diff at char {diff_pos}'
        )
        return 1

    print(f'Total HTML characters : {len(raw_html)}')
    print(f'Total DAX characters  : {len(written_text)}')
    print(f'Number of chunks      : {len(chunks)}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
