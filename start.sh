#!/bin/bash
# ============================================================================
# 知识搜索系统 - 快速启动脚本
# ============================================================================
# 使用: bash start.sh
# 或:   chmod +x start.sh && ./start.sh

echo "================================================================================"
echo "              知识搜索双智能体系统 - 快速启动"
echo "================================================================================"
echo ""

# 检查 Python
if ! command -v python3 &> /dev/null; then
    echo "❌ 错误: 未找到 Python 3"
    echo "请先安装 Python 3.8 或更高版本"
    exit 1
fi

echo "✅ Python 已安装: $(python3 --version)"
echo ""

# 显示菜单
echo "请选择要执行的操作:"
echo ""
echo "  1️⃣  快速演示 (推荐新手用户) - 30秒内完成"
echo "  2️⃣  完整演示 - 展示完整功能（需要下载模型）"
echo "  3️⃣  交互式使用 - 开始实时交互"
echo "  4️⃣  项目检查 - 验证环境和配置"
echo "  5️⃣  查看文档 - 打开文档列表"
echo "  6️⃣  退出"
echo ""
echo "================================================================================"
echo ""

read -p "请输入选择 (1-6): " choice

case $choice in
    1)
        echo ""
        echo "启动快速演示..."
        echo ""
        python3 quick_demo.py
        ;;
    2)
        echo ""
        echo "启动完整演示..."
        echo "⚠️  首次运行需要下载模型（约 1.5GB），可能需要 5-10 分钟"
        echo ""
        python3 demo.py
        ;;
    3)
        echo ""
        echo "启动交互式界面..."
        echo ""
        python3 main.py
        ;;
    4)
        echo ""
        echo "执行项目检查..."
        echo ""
        python3 check_project.py
        ;;
    5)
        echo ""
        echo "📚 可用的文档:"
        echo "  • README.md - 项目概述"
        echo "  • QUICKSTART.md - 快速开始指南"
        echo "  • DEMO_GUIDE.md - 演示程序说明"
        echo "  • QUICK_REFERENCE.md - 快速参考卡片"
        echo "  • ARCHITECTURE.md - 系统架构"
        echo "  • DEPLOYMENT.md - 部署指南"
        echo "  • PROJECT_SUMMARY.md - 技术总结"
        echo "  • PROJECT_COMPLETE.md - 项目完成总结"
        echo "  • INDEX.md - 完整文档索引"
        echo "  • DELIVERY_CHECKLIST.md - 交付清单"
        echo "  • FINAL_REPORT.md - 最终报告"
        echo ""
        read -p "输入要查看的文件名 (或按 Enter 返回): " docfile
        if [ -n "$docfile" ]; then
            if [ -f "$docfile" ]; then
                less "$docfile"
            else
                echo "❌ 文件不存在: $docfile"
            fi
        fi
        ;;
    6)
        echo "👋 再见!"
        exit 0
        ;;
    *)
        echo "❌ 无效的选择"
        exit 1
        ;;
esac

echo ""
echo "================================================================================"
echo "✨ 如需更多帮助，请查看文档:"
echo "   • DEMO_GUIDE.md - 演示和使用指南"
echo "   • QUICK_REFERENCE.md - 快速参考"
echo "   • INDEX.md - 完整文档索引"
echo "================================================================================"
