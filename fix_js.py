# 修复脚本：重新生成 data-grade8-up.js
# 使用单引号包裹所有长文本，避免双引号冲突

import re

with open('web/data-grade8-up.js', 'r', encoding='utf-8') as f:
    content = f.read()

# 找到所有 original/translation/appreciation/meaning 的值
# 把 "value" 改成 'value'（注意内部的 ' 要转义）
def to_single_quote(m):
    key = m.group(1)
    val = m.group(2)
    # 去掉 val 里已有的 \" 转义（变回 "）
    val = val.replace('\\"', '"')
    # 把 val 里的单引号转义
    val = val.replace("'", "\\'")
    return f"{key}: '{val}'"

# 匹配 key: "...(可能含换行)..."
# 用非贪婪，但 original/translation 值可能很长且含 \n
# 先把文件按行处理不靠谱，直接用 DOTALL 正则
pattern = r'(original|translation|appreciation|meaning)\s*:\s*"((?:[^"\\]|\\.)*)"\s*(?=[,\n}])'
content = re.sub(pattern, to_single_quote, content, flags=re.DOTALL)

with open('web/data-grade8-up.js', 'w', encoding='utf-8') as f:
    f.write(content)
print('done')
