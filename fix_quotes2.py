import re

with open('/Users/zhijianhuang/Code/Ancient-Chinese/web/data-grade8-up.js', 'r', encoding='utf-8') as f:
    content = f.read()

def fix_string_value(content):
    """
    逐字符扫描JS内容，找到每个双引号字符串，
    对字符串内部未转义的双引号加上转义符。
    """
    result = []
    i = 0
    n = len(content)
    fixed_count = 0

    while i < n:
        c = content[i]

        # 跳过单行注释
        if c == '/' and i + 1 < n and content[i+1] == '/':
            end = content.find('\n', i)
            if end == -1:
                end = n
            result.append(content[i:end])
            i = end
            continue

        # 跳过多行注释
        if c == '/' and i + 1 < n and content[i+1] == '*':
            end = content.find('*/', i + 2)
            if end == -1:
                end = n
            else:
                end += 2
            result.append(content[i:end])
            i = end
            continue

        # 遇到双引号字符串
        if c == '"':
            result.append('"')
            i += 1
            # 扫描字符串内容直到找到结束引号
            str_content = []
            while i < n:
                cc = content[i]
                if cc == '\\':
                    # 转义序列，原样保留
                    str_content.append(content[i:i+2])
                    i += 2
                    continue
                if cc == '"':
                    # 字符串结束
                    break
                if cc == '\n':
                    # 字符串内换行（不合法，但先原样保留）
                    str_content.append(cc)
                    i += 1
                    continue
                str_content.append(cc)
                i += 1
            result.append(''.join(str_content))
            result.append('"')
            if i < n:
                i += 1  # 跳过结束引号
            continue

        result.append(c)
        i += 1

    return ''.join(result), fixed_count

# 更简单直接的方法：逐行处理
# 对于每一行，找到 key: "value" 结构，只修复value部分内的裸引号
def fix_line(line):
    # 匹配 key: "value", 或 key: "value" 结尾
    # 找到冒号+空格+引号开始的位置
    # 用状态机处理
    result = list(line)
    # 找到第一个 ": " 后面的引号
    i = 0
    n = len(line)
    
    # 找字段值的开始引号
    in_string = False
    string_start = -1
    
    while i < n:
        c = line[i]
        if not in_string:
            if c == '"':
                in_string = True
                string_start = i
        else:
            if c == '\\':
                i += 2
                continue
            if c == '"':
                # 字符串结束，检查是不是真的结束
                # 看后面是不是 ,空白 或者 }空白 或者行尾
                rest = line[i+1:].strip()
                if rest == '' or rest.startswith(',') or rest.startswith('}') or rest.startswith(']'):
                    in_string = False
                    string_start = -1
                else:
                    # 这是字符串内部的裸引号，需要转义
                    result[i] = '\\"'
        i += 1
    
    return ''.join(result)

lines = content.split('\n')
fixed_lines = []
change_count = 0

for i, line in enumerate(lines):
    new_line = fix_line(line)
    if new_line != line:
        change_count += 1
        print(f"Fixed line {i+1}")
    fixed_lines.append(new_line)

fixed_content = '\n'.join(fixed_lines)

with open('/Users/zhijianhuang/Code/Ancient-Chinese/web/data-grade8-up.js', 'w', encoding='utf-8') as f:
    f.write(fixed_content)

print(f"\nTotal lines fixed: {change_count}")
