import re

with open('/Users/zhijianhuang/Code/Ancient-Chinese/web/data-grade8-up.js', 'r', encoding='utf-8') as f:
    content = f.read()

lines = content.split('\n')
issues = []

for ln, line in enumerate(lines, 1):
    # 匹配形如  key: "value", 的行
    m = re.match(r'^(\s*\w[\w\s]*:\s*)(")(.*?)("(?:,?\s*)?)$', line)
    if not m:
        continue
    inner = m.group(3)
    # 检查inner里有没有未转义的双引号
    j = 0
    while j < len(inner):
        if inner[j] == '\\':
            j += 2
            continue
        if inner[j] == '"':
            issues.append((ln, line.strip()[:120]))
            break
        j += 1

print(f'Found {len(issues)} issues:')
for ln, l in issues:
    print(f'  Line {ln}: {l}')
