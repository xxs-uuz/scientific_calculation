@echo off
echo =======================================================
echo 科学计算与可视化程序 - 启动器
echo =======================================================

echo.
echo [1/3] 检查 Python 环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未检测到 Python，请确保已安装 Python 并添加到了系统环境变量 PATH.
    pause
    exit /b 1
)

echo.
echo [2/3] 检查并安装所需的依赖库...
pip install -r requirements.txt
if errorlevel 1 (
    echo [警告] 依赖安装过程中可能出现了一些错误，我们将尝试继续启动程序...
)

echo.
echo [3/3] 启动 Streamlit 可视化界面...
echo 稍后浏览器将自动打开，如果没有，请手动访问控制台输出的本地链接。
echo (按 Ctrl+C 可以停止程序)
echo.

streamlit run app.py

pause
