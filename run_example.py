#!/usr/bin/env python3
"""
天龙引擎报告系统 - 示例运行脚本
演示系统的主要功能和用法
"""

import os
import sys
from datetime import datetime

def print_header(title):
    """打印标题"""
    print("\n" + "="*80)
    print(f" {title}")
    print("="*80)

def run_basic_example():
    """运行基础示例"""
    print_header("天龙引擎报告系统 - 基础示例")
    
    # 添加项目根目录到路径
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    
    try:
        from main import TianlongReportSystem
        
        # 创建系统实例
        system = TianlongReportSystem()
        
        # 定义文件路径
        data_dir = os.path.join(os.path.dirname(__file__), "data")
        output_dir = os.path.join(os.path.dirname(__file__), "reports")
        sample_file = os.path.join(data_dir, "sample.csv")
        
        print(f"📁 数据目录: {data_dir}")
        print(f"📁 输出目录: {output_dir}")
        print(f"📄 示例文件: {sample_file}")
        
        # 确保输出目录存在
        os.makedirs(output_dir, exist_ok=True)
        
        print("\n🚀 开始运行报告生成流程...")
        
        # 运行报告系统
        success = system.run(sample_file, output_dir, template="professional")
        
        if success:
            print("\n✅ 示例运行成功！")
            print(f"📊 报告已保存到: {output_dir}")
            
            # 显示生成的文件
            if os.path.exists(output_dir):
                files = os.listdir(output_dir)
                if files:
                    print(f"📁 生成的文件:")
                    for file in files:
                        filepath = os.path.join(output_dir, file)
                        size = os.path.getsize(filepath)
                        print(f"   - {file} ({size} 字节)")
                else:
                    print("⚠️  输出目录为空")
        else:
            print("\n❌ 示例运行失败！")
            
    except Exception as e:
        print(f"\n❌ 运行出错: {str(e)}")
        import traceback
        traceback.print_exc()

def run_data_loader_example():
    """运行数据加载器示例"""
    print_header("数据加载器示例")
    
    try:
        from modules.data_loader import DataLoader
        
        # 创建数据加载器
        loader = DataLoader()
        
        # 定义文件路径
        data_dir = os.path.join(os.path.dirname(__file__), "data")
        sample_file = os.path.join(data_dir, "sample.csv")
        
        print(f"📄 加载文件: {sample_file}")
        
        # 加载文件
        file_info = loader.load_file(sample_file)
        
        print(f"\n📊 文件信息:")
        print(f"   文件名: {file_info['filename']}")
        print(f"   记录数: {file_info['records']}")
        print(f"   列数量: {len(file_info['columns'])}")
        print(f"   列名称: {', '.join(file_info['columns'])}")
        
        # 验证数据
        validation = loader.validate_data(file_info)
        
        print(f"\n🔍 数据验证结果:")
        print(f"   质量评级: {validation['quality_rating']}")
        print(f"   缺失值: {validation['missing_values']} ({validation['missing_percentage']}%)")
        print(f"   重复记录: {validation['duplicate_records']} ({validation['duplicate_percentage']}%)")
        
        # 显示统计信息
        stats = loader.get_statistics()
        
        print(f"\n📈 加载统计:")
        for key, value in stats.items():
            print(f"   {key}: {value}")
            
    except Exception as e:
        print(f"\n❌ 数据加载器示例出错: {str(e)}")

def run_advanced_example():
    """运行高级示例"""
    print_header("高级功能示例")
    
    try:
        from main import TianlongReportSystem
        
        # 创建系统实例
        system = TianlongReportSystem()
        
        # 定义文件路径
        data_dir = os.path.join(os.path.dirname(__file__), "data")
        output_dir = os.path.join(os.path.dirname(__file__), "reports", "advanced")
        sample_file = os.path.join(data_dir, "sample.csv")
        
        # 确保输出目录存在
        os.makedirs(output_dir, exist_ok=True)
        
        print("🔄 测试不同模板...")
        
        templates = ["professional", "simple", "detailed"]
        
        for template in templates:
            print(f"\n📝 使用模板: {template}")
            
            # 运行报告系统
            success = system.run(sample_file, output_dir, template=template)
            
            if success:
                print(f"   ✅ {template} 模板生成成功")
            else:
                print(f"   ❌ {template} 模板生成失败")
        
        print(f"\n📁 所有报告已保存到: {output_dir}")
        
    except Exception as e:
        print(f"\n❌ 高级示例出错: {str(e)}")

def check_system_requirements():
    """检查系统要求"""
    print_header("系统要求检查")
    
    requirements = {
        "Python版本": sys.version.split()[0],
        "操作系统": sys.platform,
        "工作目录": os.getcwd(),
        "项目路径": os.path.dirname(os.path.abspath(__file__)),
        "当前时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    print("📋 系统信息:")
    for key, value in requirements.items():
        print(f"   {key}: {value}")
    
    # 检查必要目录
    required_dirs = ["data", "templates", "config", "modules"]
    missing_dirs = []
    
    for dir_name in required_dirs:
        dir_path = os.path.join(os.path.dirname(__file__), dir_name)
        if os.path.exists(dir_path):
            print(f"   ✅ 目录存在: {dir_name}")
        else:
            print(f"   ❌ 目录缺失: {dir_name}")
            missing_dirs.append(dir_name)
    
    if missing_dirs:
        print(f"\n⚠️  缺失目录: {', '.join(missing_dirs)}")
        print("   请确保项目结构完整")
    else:
        print("\n✅ 所有必要目录都存在")

def main():
    """主函数"""
    print_header("天龙引擎报告系统 - 示例运行程序")
    print("版本: 1.0.0 | 作者: 李凌 (天龙引擎主理人)")
    print("="*80)
    
    # 检查系统要求
    check_system_requirements()
    
    # 运行示例
    run_basic_example()
    run_data_loader_example()
    run_advanced_example()
    
    # 总结
    print_header("示例运行完成")
    
    summary = """
    🎉 天龙引擎报告系统示例运行完成！
    
    📚 您已经体验了以下功能：
    1. ✅ 基础报告生成流程
    2. ✅ 数据加载和验证
    3. ✅ 多模板支持
    4. ✅ 系统要求检查
    
    🚀 下一步建议：
    1. 查看生成的报告文件
    2. 修改配置文件以适应您的需求
    3. 添加您的数据文件进行测试
    4. 自定义报告模板
    
    📖 更多资源：
    - 完整文档: docs/ 目录
    - 配置说明: config/config.example.yaml
    - 示例代码: run_example.py
    
    💡 提示：
    使用以下命令运行完整系统：
    python main.py --input data/sample.csv --output reports/
    
    祝您使用愉快！
    """
    
    print(summary)

if __name__ == "__main__":
    main()