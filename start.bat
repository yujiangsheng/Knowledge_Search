@echo off
REM ============================================================================
REM 知识搜索系统 - Windows 快速启动脚本
REM ============================================================================
REM 使用: start.bat

setlocal enabledelayedexpansion

cls
echo ================================================================================
echo.               知识搜索双智能体系统 - 快速启动
echo ================================================================================
echo.

REM 检查 Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ 错误: 未找到 Python
    echo 请先安装 Python 3.8 或更高版本
    pause
    exit /b 1
)

for /f "tokens=*" %%i in ('python --version') do set PYTHON_VER=%%i
echo ✅ Python 已安装: %PYTHON_VER%
echo.

:menu
echo 请选择要执行的操作:
echo.
echo   1️⃣  快速演示 (推荐新手用户) - 30秒内完成
echo   2️⃣  完整演示 - 展示完整功能（需要下载模型）
echo   3️⃣  交互式使用 - 开始实时交互
echo   4️⃣  项目检查 - 验证环境和配置
echo   5️⃣  查看文档 - 打开文档列表
echo   6️⃣  退出
echo.
echo ================================================================================
echo.

set /p choice="请输入选择 (1-6): "

if "%choice%"=="1" goto demo_quick
if "%choice%"=="2" goto demo_full
if "%choice%"=="3" goto demo_interactive
if "%choice%"=="4" goto demo_check
if "%choice%"=="5" goto demo_docs
if "%choice%"=="6" goto demo_exit

echo ❌ 无效的选择
timeout /t 2
cls
goto menu

:demo_quick
echo.
echo 启动快速演示...
echo.
python quick_demo.py
pause
exit /b 0

:demo_full
echo.
echo 启动完整演示...
echo ⚠️  首次运行需要下载模型（约 1.5GB），可能需要 5-10 分钟
echo.
python demo.py
pause
exit /b 0

:demo_interactive
echo.
echo 启动交互式界面...
echo.
python main.py
pause
exit /b 0

:demo_check
echo.
echo 执行项目检查...
echo.
python check_project.py
pause
exit /b 0

:demo_docs
cls
echo 📚 可用的文档:
echo   • README.md - 项目概述
echo   • QUICKSTART.md - 快速开始指南
echo   • DEMO_GUIDE.md - 演示程序说明
echo   • QUICK_REFERENCE.md - 快速参考卡片
echo   • ARCHITECTURE.md - 系统架构
echo   • DEPLOYMENT.md - 部署指南
echo   • PROJECT_SUMMARY.md - 技术总结
echo   • PROJECT_COMPLETE.md - 项目完成总结
echo   • INDEX.md - 完整文档索引
echo   • DELIVERY_CHECKLIST.md - 交付清单
echo   • FINAL_REPORT.md - 最终报告
echo.
set /p docfile="输入要查看的文件名 (或按 Enter 返回): "
if defined docfile (
    if exist "!docfile!" (
        start notepad "!docfile!"
        timeout /t 1
    ) else (
        echo ❌ 文件不存在: !docfile!
        pause
    )
)
cls
goto menu

:demo_exit
echo 👋 再见!
exit /b 0

endlocal
