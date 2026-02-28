#!/usr/bin/env python3
"""
天龙引擎报告系统 - 基础测试
"""

import unittest
import os
import sys

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import TianlongReportSystem

class TestTianlongReportSystem(unittest.TestCase):
    """测试天龙引擎报告系统"""
    
    def setUp(self):
        """测试前准备"""
        self.system = TianlongReportSystem()
        self.test_data_file = os.path.join(os.path.dirname(__file__), "..", "data", "sample.csv")
    
    def test_system_initialization(self):
        """测试系统初始化"""
        self.assertEqual(self.system.version, "1.0.0")
        self.assertEqual(self.system.author, "李凌 (天龙引擎主理人)")
        self.assertIsNotNone(self.system.start_time)
    
    def test_load_data(self):
        """测试数据加载"""
        data = self.system.load_data(self.test_data_file)
        
        self.assertIn("filename", data)
        self.assertIn("records", data)
        self.assertIn("columns", data)
        self.assertEqual(data["filename"], "sample.csv")
        self.assertEqual(data["records"], 150)  # 模拟数据中的值
    
    def test_analyze_data(self):
        """测试数据分析"""
        data = self.system.load_data(self.test_data_file)
        analysis = self.system.analyze_data(data)
        
        self.assertIn("data_quality", analysis)
        self.assertIn("key_insights", analysis)
        self.assertIn("analysis_time", analysis)
        self.assertIsInstance(analysis["key_insights"], list)
    
    def test_generate_report(self):
        """测试报告生成"""
        data = self.system.load_data(self.test_data_file)
        analysis = self.system.analyze_data(data)
        report = self.system.generate_report(data, analysis)
        
        self.assertIn("title", report)
        self.assertIn("sections", report)
        self.assertIn("statistics", report)
        self.assertIsInstance(report["sections"], list)
        self.assertGreater(len(report["sections"]), 0)
    
    def test_save_report(self):
        """测试报告保存"""
        import tempfile
        
        data = self.system.load_data(self.test_data_file)
        analysis = self.system.analyze_data(data)
        report = self.system.generate_report(data, analysis)
        
        with tempfile.TemporaryDirectory() as temp_dir:
            result = self.system.save_report(report, temp_dir)
            
            self.assertIn("filename", result)
            self.assertIn("format", result)
            self.assertIn("size", result)
            self.assertEqual(result["format"], "docx")
    
    def test_full_workflow(self):
        """测试完整工作流"""
        import tempfile
        
        with tempfile.TemporaryDirectory() as temp_dir:
            success = self.system.run(self.test_data_file, temp_dir)
            self.assertTrue(success)

class TestCommandLine(unittest.TestCase):
    """测试命令行接口"""
    
    def test_version_flag(self):
        """测试版本标志"""
        import subprocess
        
        result = subprocess.run(
            [sys.executable, os.path.join(os.path.dirname(__file__), "..", "main.py"), "--version"],
            capture_output=True,
            text=True
        )
        
        self.assertIn("天龙引擎报告系统", result.stdout)
        self.assertEqual(result.returncode, 0)

if __name__ == "__main__":
    unittest.main()