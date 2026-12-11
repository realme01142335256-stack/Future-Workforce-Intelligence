import pathlib
import re
import sys

html = pathlib.Path('src/index.html').read_text(encoding='utf-8')
dax = pathlib.Path('dist/attrition_page.dax.txt').read_text(encoding='utf-8')

checks = []
checks.append(('No double quotes in HTML', '"' not in html))
checks.append(('No raw & or HTML entity in HTML', not re.findall(r'(?<!\&)\&(?!\&)[a-zA-Z0-9#]*;?', html)))
checks.append(('No // comments in JS', not re.findall(r"(?<![:'])\\/\\/", html)))
checks.append(('DAX starts correctly', dax.startswith('Attrition Page = \n"<iframe ')))
checks.append(('DAX ends correctly', dax.strip().endswith('""></iframe>"')))

parts = dax.split(' &\n')
checks.append(('>=1 DAX chunks', len(parts) >= 1))
for i, p in enumerate(parts):
    checks.append((f'Part {i + 1} <= 29000 ({len(p)} chars)', len(p) <= 29000))

checks.append(('Single page (no tablist)', "role='tablist'" not in html))
checks.append(('Has DEMO constant', 'var DEMO=' in html))
checks.append(('Has DEMO_RESULTS constant', 'var DEMO_RESULTS=' in html))
checks.append(('Has I18N dictionary', 'var I18N=' in html))
checks.append(('Has EXPLAIN_FEATURES constant', 'var EXPLAIN_FEATURES=' in html))
checks.append(('Has RIGHT_PANEL constant', 'var RIGHT_PANEL=' in html))
checks.append(('Has picker ARIA', "aria-haspopup='listbox'" in html and "role='listbox'" in html and "'role','option'" in html))
checks.append(('Has dark theme selector (unquoted)', '.app[data-theme=dark]' in html))
checks.append(('Has lamp toggle', "id='lamp-btn'" in html and 'aria-pressed' in html))
checks.append(('Has logical CSS properties', 'border-inline-start' in html and 'inset-inline' in html))
checks.append(('Has aria-modal dialog', "aria-modal='true'" in html))
checks.append(('Has prefers-reduced-motion', 'prefers-reduced-motion' in html))
checks.append(('Has analysis section (renderWhy)', 'renderWhy' in html))
checks.append(('Has explanation sentences (renderC1)', 'renderC1' in html))
checks.append(('Has diverging bars (renderC2)', 'renderC2' in html))
checks.append(('Has agreement matrix (renderC3)', 'renderC3' in html))
checks.append(('Has what-if analysis (runAnalysis)', 'runAnalysis' in html))
checks.append(('Has worker pool (runPool)', 'runPool' in html))
checks.append(('Has empty state (emp-st)', 'emp-st' in html))
checks.append(('Has diverging bar list (dv-list)', 'dv-list' in html))
checks.append(('Has matrix cell (mx-cell)', 'mx-cell' in html))
checks.append(('Has why section (why-sec)', 'why-sec' in html))
checks.append(('Has demo footer (demo-foot)', 'demo-foot' in html))
checks.append(('Has clearFields', 'clearFields' in html))
checks.append(('Has markDirty', 'markDirty' in html))
checks.append(('Has findMatchingDemo', 'findMatchingDemo' in html))
checks.append(('No old renderHeatmap', 'renderHeatmap' not in html))
checks.append(('No old renderBars', 'renderBars' not in html))
checks.append(('No old renderAttrTable', 'renderAttrTable' not in html))
checks.append(('No old RESULTS cache', 'var RESULTS=' not in html))
checks.append(('No old loadReadyEmployees', 'loadReadyEmployees' not in html))
checks.append(('No localStorage', 'localStorage' not in html and 'sessionStorage' not in html))
checks.append(('No window.top', 'window.top' not in html))
checks.append(('API URL intact', 'https://attrition-api-as1g.onrender.com' in html))
checks.append(('No CDN links', 'cdn.' not in html and 'cdnjs' not in html and 'jsdelivr' not in html))

all_pass = True
for label, ok in checks:
    status = 'OK  ' if ok else 'FAIL'
    if not ok:
        all_pass = False
    print(f'{status}  {label}')

print(f'\n{len(checks)} checks total, {"all passed" if all_pass else "SOME FAILED"}')
sys.exit(0 if all_pass else 1)
