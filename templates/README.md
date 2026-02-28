# 报告模板目录

## 模板说明
此目录包含天龙引擎报告系统的报告模板文件。模板使用Jinja2语法，支持动态内容填充。

## 模板文件结构

### 1. 专业报告模板 (professional.docx)
- **用途**: 正式场合的专业报告
- **特点**: 包含封面、目录、页眉页脚、专业排版
- **适用场景**: 客户汇报、正式文档、项目总结

### 2. 简洁报告模板 (simple.docx)
- **用途**: 日常汇报的简洁报告
- **特点**: 简洁明了，重点突出，快速生成
- **适用场景**: 团队周报、进度更新、快速分析

### 3. 详细报告模板 (detailed.docx)
- **用途**: 包含详细分析和数据的完整报告
- **特点**: 结构完整，数据分析深入，图表丰富
- **适用场景**: 深度分析、研究报告、决策支持

## 模板变量
模板支持以下变量：

### 系统变量
- `{{ report_title }}` - 报告标题
- `{{ report_date }}` - 报告日期
- `{{ author }}` - 报告作者
- `{{ version }}` - 系统版本

### 数据变量
- `{{ data_source }}` - 数据来源
- `{{ record_count }}` - 记录数量
- `{{ analysis_date }}` - 分析日期
- `{{ data_quality }}` - 数据质量评级

### 分析变量
- `{{ key_insights }}` - 关键洞察列表
- `{{ recommendations }}` - 建议措施列表
- `{{ statistics }}` - 统计信息
- `{{ charts }}` - 图表数据

### 章节变量
- `{{ executive_summary }}` - 执行摘要
- `{{ methodology }}` - 分析方法
- `{{ findings }}` - 研究发现
- `{{ conclusions }}` - 结论
- `{{ appendix }}` - 附录

## 创建自定义模板

### 步骤1: 创建模板文件
1. 复制现有模板作为基础
2. 修改模板内容和样式
3. 保存为 `.docx` 格式

### 步骤2: 配置模板变量
在模板中使用Jinja2语法插入变量：
```html
<h1>{{ report_title }}</h1>
<p>报告日期: {{ report_date }}</p>
<p>分析人员: {{ author }}</p>
```

### 步骤3: 注册模板
在 `config/config.yaml` 中添加模板配置：
```yaml
report:
  templates:
    my_custom_template:
      name: "我的自定义模板"
      description: "适用于特定场景的自定义模板"
      file: "templates/my_custom_template.docx"
```

## 模板开发指南

### 1. 样式设计原则
- **一致性**: 保持整体风格一致
- **可读性**: 确保内容清晰易读
- **专业性**: 符合行业标准
- **灵活性**: 支持不同内容长度

### 2. 布局建议
- 使用标准纸张大小 (A4)
- 设置合适的页边距
- 使用清晰的标题层级
- 合理分配图表位置

### 3. 内容组织
- 封面页 (可选)
- 目录 (超过5页时建议添加)
- 执行摘要
- 正文内容
- 结论和建议
- 附录 (可选)

### 4. 图表集成
- 预留图表位置
- 设置合适的图表尺寸
- 添加图表标题和说明
- 确保图表清晰可读

## 示例模板

### 基础模板结构
```html
<!DOCTYPE html>
<html>
<head>
    <title>{{ report_title }}</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; }
        h1 { color: #333; border-bottom: 2px solid #4CAF50; }
        .section { margin-bottom: 30px; }
        .insight { background-color: #f9f9f9; padding: 15px; border-left: 4px solid #4CAF50; }
    </style>
</head>
<body>
    <h1>{{ report_title }}</h1>
    <div class="section">
        <h2>执行摘要</h2>
        <p>{{ executive_summary }}</p>
    </div>
    <div class="section">
        <h2>关键洞察</h2>
        <div class="insight">
            {{ key_insights }}
        </div>
    </div>
</body>
</html>
```

## 故障排除

### 常见问题
1. **模板无法加载**: 检查文件路径和权限
2. **变量未替换**: 检查变量名称和Jinja2语法
3. **样式丢失**: 确保样式正确嵌入
4. **图表不显示**: 检查图表数据和渲染设置

### 调试方法
1. 启用调试模式查看详细错误
2. 检查模板文件格式
3. 验证变量数据
4. 查看系统日志

## 最佳实践

### 模板设计
1. 保持模板简洁，避免过度设计
2. 使用标准字体和颜色
3. 预留足够的空白区域
4. 测试不同数据量的显示效果

### 性能优化
1. 压缩模板文件大小
2. 减少不必要的样式
3. 优化图片和图表
4. 使用缓存机制

### 维护建议
1. 定期更新模板库
2. 备份重要模板
3. 记录模板变更历史
4. 收集用户反馈

## 资源链接
- [Jinja2文档](https://jinja.palletsprojects.com/)
- [python-docx文档](https://python-docx.readthedocs.io/)
- [天龙引擎文档](https://docs.tianlong-engine.com/)

---
**最后更新**: 2026年2月26日  
**维护人员**: 天龙引擎团队