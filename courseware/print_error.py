# Create a Python file
import sys

print("A normal message.")
# 若想要把錯誤訊息發送到標準錯誤串流，則必須使用print()的「file= 」關鍵字引數來指定：
print("A scary error occurred.", file=sys.stderr)

# 執行後會建立 print_error.py。
