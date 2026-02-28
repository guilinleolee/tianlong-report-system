# 天龙引擎报告系统 - 快速入门指南

## 简介
天龙引擎报告系统是一个基于Python的自动化报告生成系统，能够帮助您快速将数据转换为专业的分析报告。

## 系统要求
- Python 3.8 或更高版本
- 至少 2GB 可用内存
- 500MB 可用磁盘空间

## 安装步骤

### 1. 下载项目
```bash
git clone https://github.com/yourusername/tianlong_report_system.git
cd tianlong_report_system
```

### 2. 安装依赖
```bash
pip install -r requirements.txt
```

### 3. 配置系统
```bash
# 复制配置文件
cp config/config.example.yaml config/config.yaml

# 编辑配置文件（根据需求修改）
# nano config/config.yaml
```

## 快速开始

### 示例1: 生成基本报告
```bash
# 使用示例数据生成报告
python main.py --input data/sample.csv --output reports/
```

### 示例2: 使用特定模板
```bash
# 使用专业模板生成报告
python main.py --input data/sample.csv --output reports/ --template professional
```

### 示例3: 批量处理
```bash
# 处理目录中的所有文件
python main.py --input data/ --output reports/ --template simple
```

## 核心功能演示

### 1. 数据加载
```python
from modules.data_loader import DataLoader

loader = DataLoader()
data = loader.load_file("data/sample.csv")
print(f"加载了 {data['records']} 条记录")
```

### 2. 数据分析
```python
from main import TianlongReportSystem

system = TianlongReportSystem()
data = system.load_data("data/sample.csv")
analysis = system.analyze_data(data)
print(f"数据分析完成: {analysis['data_quality']}")
```

### 3. 报告生成
```python
report = system.generate_report(data, analysis, template="professional")
print(f"报告标题: {report['title']}")
```

### 4. 报告保存
```python
result = system.save_report(report, "reports/")
print(f"报告已保存: {result['filename']}")
```

## 配置文件详解

### 主要配置项
```yaml
# 系统配置
system:
  name: "天龙引擎报告系统"
  language: "zh-CN"
  
# 报告配置
report:
  default_template: "professional"
  output_format: "docx"
  
# 数据配置
data:
  input_directory: "./data"
  validation:
    check_missing_values: true
```

### 自定义模板
1. 在 `templates/` 目录创建新模板
2. 在 `config/config.yaml` 中注册模板
3. 使用 `--template` 参数指定模板

## 命令行参数

### 基本参数
```bash
python main.py --input <文件或目录> --output <输出目录>
```

### 可选参数
- `--template` 或 `-t`: 指定报告模板 (默认: professional)
- `--format` 或 `-f`: 指定输出格式 (默认: docx)
- `--config` 或 `-c`: 指定配置文件路径
- `--verbose` 或 `-v`: 显示详细输出
- `--version`: 显示版本信息

### 示例命令
```bash
# 完整命令示例
python main.py -i data/sample.csv -o reports/ -t detailed -v

# 批量处理命令
python main.py -i data/ -o monthly_reports/ -t professional
```

## 数据格式支持

### 支持的文件格式
- CSV 文件 (.csv)
- Excel 文件 (.xlsx, .xls)
- JSON 文件 (.json)
- 文本文件 (.txt)

### 数据要求
1. **CSV文件**: 使用UTF-8编码，逗号分隔
2. **Excel文件**: 支持多个工作表
3. **JSON文件**: 标准JSON格式
4. **文本文件**: 每行一条记录

### 示例数据格式
```csv
姓名,年龄,部门,绩效,日期
张三,28,技术部,优秀,2024-01-15
李四,35,市场部,良好,2024-01-16
```

## 报告模板

### 内置模板
1. **professional** (专业模板): 正式场合使用
2. **simple** (简洁模板): 日常汇报使用
3. **detailed** (详细模板): 深度分析使用

### 模板特点
- **专业模板**: 包含封面、目录、页眉页脚
- **简洁模板**: 重点突出，快速生成
- **详细模板**: 分析深入，图表丰富

## 输出格式

### 支持的格式
- Microsoft Word (.docx)
- HTML 网页 (.html)
- Excel 文件 (.xlsx)
- PDF 文件 (需要额外配置)

### 输出文件命名
报告文件按以下格式自动命名：
```
report_YYYYMMDD_HHMMSS.docx
```

例如: `report_20240226_101530.docx`

## 高级功能

### 1. 自定义分析模块
```python
# 创建自定义分析模块
from modules.custom_analyzer import CustomAnalyzer

analyzer = CustomAnalyzer()
results = analyzer.analyze(data)
```

### 2. 集成外部系统
```python
# 集成N8N工作流
from integrations.n8n_integration import N8NIntegration

n8n = N8NIntegration()
n8n.send_report(report, webhook_url="https://your-n8n.com/webhook")
```

### 3. 自动化调度
```bash
# 使用cron定时任务
0 9 * * * cd /path/to/tianlong_report_system && python main.py -i data/ -o reports/
```

## 故障排除

### 常见问题

#### 1. 依赖安装失败
```bash
# 升级pip
pip install --upgrade pip

# 使用国内镜像
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

#### 2. 文件编码问题
```bash
# 转换文件编码
iconv -f GBK -t UTF-8 input.csv > output.csv
```

#### 3. 内存不足
```bash
# 处理大型文件时使用分块读取
python main.py --input large_file.csv --chunk-size 10000
```

### 调试模式
```bash
# 启用调试输出
python main.py --input data/sample.csv --verbose

# 查看详细日志
tail -f logs/tianlong_report_system.log
```

## 性能优化

### 处理大型文件
1. 使用分块读取 (`--chunk-size`)
2. 启用缓存 (`performance.cache_enabled`)
3. 增加工作线程 (`performance.max_workers`)

### 内存管理
1. 限制文件大小 (`limits.max_file_size_mb`)
2. 及时释放内存
3. 使用生成器处理数据

## 安全注意事项

### 数据保护
1. 启用敏感数据脱敏 (`security.data_protection.mask_sensitive_data`)
2. 设置访问控制 (`security.access_control`)
3. 定期备份重要数据

### 系统安全
1. 定期更新依赖包
2. 监控系统日志
3. 设置防火墙规则

## 获取帮助

### 文档资源
- 完整文档: `docs/` 目录
- 示例代码: `examples/` 目录
- API参考: `docs/api.md`

### 支持渠道
1. GitHub Issues: 报告问题和功能请求
2. 邮件支持: support@tianlong-engine.com
3. 社区论坛: https://community.tianlong-engine.com

### 常见问题解答
1. **Q: 系统支持中文吗？**
   A: 是的，系统完全支持中文界面和报告。

2. **Q: 可以自定义报告样式吗？**
   A: 可以，通过修改模板文件实现完全自定义。

3. **Q: 处理速度如何？**
   A: 处理1000条记录约需2-3秒，性能可配置优化。

## 下一步
1. 阅读完整文档了解高级功能
2. 查看示例代码学习最佳实践
3. 参与社区贡献改进系统

---
**祝您使用愉快！**

天龙引擎团队
2026年2月26日