#!/bin/bash

echo "======================================================="
echo "科学计算与可视化程序 - 启动器"
echo "======================================================="
echo ""

# Check if python3 is available
if command -v python3 &>/dev/null; then
    PYTHON_CMD="python3"
    PIP_CMD="pip3"
elif command -v python &>/dev/null; then
    PYTHON_CMD="python"
    PIP_CMD="pip"
else
    echo "[错误] 未检测到 Python，请确保已安装 Python。"
    exit 1
fi

echo "[1/3] 检测到 Python: $($PYTHON_CMD --version)"

echo ""
echo "[2/3] 检查并安装所需的依赖库..."
$PIP_CMD install -r requirements.txt

echo ""
echo "[3/3] 启动 Streamlit 可视化界面..."
echo "稍后浏览器将自动打开，如果没有，请手动访问控制台输出的本地链接。"
echo "(按 Ctrl+C 可以停止程序)"
echo ""

$PYTHON_CMD -m streamlit run app.py
