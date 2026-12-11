import pathlib
import re
import sys

SRC = pathlib.Path('src/index.html')
OUT = pathlib.Path('dist/attrition_page.dax.txt')
MAX_CHUNK = 29000


def minify_css(css):
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    css = re.sub(r'\s+', ' ', css)
    css = re.sub(r'\s*([{}};])\s*', r'\1', css)
    css = re.sub(r'([:,])\s+', r'\1', css)
    css = re.sub(r';}', '}', css)
    return css.strip()


def minify_js(js):
    tokens = []
    i = 0
    n = len(js)
    while i < n:
        c = js[i]
        if c == "'":
            j = i + 1
            while j < n:
                if js[j] == '\\':
                    j += 2
                elif js[j] == "'":
                    j += 1
                    break
                else:
                    j += 1
            tokens.append(('S', js[i:j]))
            i = j
        elif js[i:i + 2] == '/*':
            end = js.find('*/', i + 2)
            i = n if end == -1 else end + 2
        elif c in ' \t\r\n':
            while i < n and js[i] in ' \t\r\n':
                i += 1
            if tokens and tokens[-1][0] != 'W':
                tokens.append(('W', ' '))
        elif re.match(r'[A-Za-z0-9_$]', c):
            j = i + 1
            while j < n and re.match(r'[A-Za-z0-9_$]', js[j]):
                j += 1
            tokens.append(('I', js[i:j]))
            i = j
        else:
            tokens.append(('P', c))
            i += 1
    out = []
    for idx, (kind, val) in enumerate(tokens):
        if kind == 'W':
            prev = tokens[idx - 1] if idx > 0 else None
            nxt = tokens[idx + 1] if idx + 1 < len(tokens) else None
            if prev and nxt and prev[0] == 'I' and nxt[0] == 'I':
                out.append(' ')
            elif prev and nxt and prev[1] in '+-' and nxt[1] == prev[1]:
                out.append(' ')
        else:
            out.append(val)
    return ''.join(out)


def minify_html(html):
    html = re.sub(r'<style>(.*?)</style>', lambda m: '<style>' + minify_css(m.group(1)) + '</style>', html, flags=re.S)
    html = re.sub(r'<script>(.*?)</script>', lambda m: '<script>\n' + minify_js(m.group(1)) + '\n</script>', html, flags=re.S)
    lines = []
    in_script = False
    for ln in html.splitlines():
        s = ln.strip()
        if not s:
            continue
        if s == '<script>':
            in_script = True
        elif s == '</script>':
            in_script = False
        lines.append(s if in_script else re.sub(r'>\s+<', '><', s))
    return '\n'.join(lines)


def safe_split_dax(payload, limit):
    # Each chunk becomes '"..content.."' so actual content limit = limit - 2
    content_limit = limit - 2
    if len(payload) <= content_limit:
        return ['"' + payload + '"']
    chunks = []
    pos = 0
    while pos < len(payload):
        end = min(len(payload), pos + content_limit)
        if end < len(payload):
            # Try to split at newline boundary
            nl = payload.rfind('\n', pos, end)
            if nl > pos + content_limit // 2:
                end = nl + 1
            # Never split inside a double-quote (DAX uses "" for escaping)
            while end > pos and payload[end - 1] == '"':
                end -= 1
        chunks.append('"' + payload[pos:end] + '"')
        pos = end
    return chunks


def main():
    raw = SRC.read_text(encoding='utf-8')
    if '"' in raw:
        sys.exit('ERROR: Double quotes found in src/index.html')
    bad_amps = re.findall(r'(?<!&)&(?!&)[a-zA-Z0-9#]*;?', raw)
    if bad_amps:
        sys.exit('ERROR: Raw & or HTML entity found: ' + str(bad_amps[:5]))

    mini = minify_html(raw)
    if '"' in mini:
        sys.exit('ERROR: Double quotes found after minification')

    open_wrap = "<iframe style='width:100%;height:100vh;border:0' srcdoc=\"\""
    close_wrap = "\"\"></iframe>"
    payload = open_wrap + mini + close_wrap
    chunks = safe_split_dax(payload, MAX_CHUNK)

    dax = 'Attrition Page = \n' + ' &\n'.join(chunks) + '\n'
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(dax, encoding='utf-8')

    print(f'src/index.html chars : {len(raw)}')
    print(f'minified HTML chars  : {len(mini)}')
    print(f'DAX payload chars    : {len(payload)}')
    print(f'DAX measure chars    : {len(dax)}')
    print(f'DAX literal chunks   : {len(chunks)}')
    for idx, ch in enumerate(chunks, 1):
        print(f'  chunk {idx} chars      : {len(ch)}')
        if len(ch) > MAX_CHUNK:
            sys.exit(f'ERROR: Chunk {idx} exceeds MAX_CHUNK ({len(ch)} > {MAX_CHUNK})')


if __name__ == '__main__':
    main()
