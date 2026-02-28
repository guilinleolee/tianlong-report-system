#!/usr/bin/env python3
"""
天龙引擎报告系统 - 数据加载模块
功能: 加载和处理各种格式的数据文件
"""

import os
import pandas as pd
from datetime import datetime
from typing import Dict, List, Any, Optional

class DataLoader:
    """数据加载器类"""
    
    SUPPORTED_FORMATS = ['.csv', '.xlsx', '.xls', '.json', '.txt']
    
    def __init__(self):
        self.loaded_files = []
        self.stats = {
            'total_files': 0,
            'total_records': 0,
            'successful_loads': 0,
            'failed_loads': 0
        }
    
    def detect_format(self, filepath: str) -> str:
        """检测文件格式"""
        _, ext = os.path.splitext(filepath)
        ext = ext.lower()
        
        if ext in self.SUPPORTED_FORMATS:
            return ext
        else:
            raise ValueError(f"不支持的文件格式: {ext}. 支持格式: {self.SUPPORTED_FORMATS}")
    
    def load_csv(self, filepath: str) -> pd.DataFrame:
        """加载CSV文件"""
        try:
            df = pd.read_csv(filepath, encoding='utf-8')
            print(f"[INFO] CSV文件加载成功: {filepath} ({len(df)} 条记录)")
            return df
        except Exception as e:
            print(f"[ERROR] CSV文件加载失败: {filepath} - {str(e)}")
            raise
    
    def load_excel(self, filepath: str) -> pd.DataFrame:
        """加载Excel文件"""
        try:
            df = pd.read_excel(filepath)
            print(f"[INFO] Excel文件加载成功: {filepath} ({len(df)} 条记录)")
            return df
        except Exception as e:
            print(f"[ERROR] Excel文件加载失败: {filepath} - {str(e)}")
            raise
    
    def load_json(self, filepath: str) -> pd.DataFrame:
        """加载JSON文件"""
        try:
            df = pd.read_json(filepath)
            print(f"[INFO] JSON文件加载成功: {filepath} ({len(df)} 条记录)")
            return df
        except Exception as e:
            print(f"[ERROR] JSON文件加载失败: {filepath} - {str(e)}")
            raise
    
    def load_text(self, filepath: str) -> pd.DataFrame:
        """加载文本文件"""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                lines = f.readlines()
            
            # 将文本转换为DataFrame
            data = {'line_number': list(range(1, len(lines) + 1)),
                   'content': lines}
            df = pd.DataFrame(data)
            
            print(f"[INFO] 文本文件加载成功: {filepath} ({len(df)} 行)")
            return df
        except Exception as e:
            print(f"[ERROR] 文本文件加载失败: {filepath} - {str(e)}")
            raise
    
    def load_file(self, filepath: str) -> Dict[str, Any]:
        """加载单个文件"""
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"文件不存在: {filepath}")
        
        file_format = self.detect_format(filepath)
        filename = os.path.basename(filepath)
        file_size = os.path.getsize(filepath)
        
        print(f"[INFO] 正在加载文件: {filename} (格式: {file_format}, 大小: {file_size} 字节)")
        
        try:
            # 根据格式调用相应的加载方法
            if file_format == '.csv':
                df = self.load_csv(filepath)
            elif file_format in ['.xlsx', '.xls']:
                df = self.load_excel(filepath)
            elif file_format == '.json':
                df = self_json(filepath)
            elif file_format == '.txt':
                df = self.load_text(filepath)
            else:
                raise ValueError(f"未实现的格式: {file_format}")
            
            # 收集文件信息
            file_info = {
                'filename': filename,
                'filepath': filepath,
                'format': file_format,
                'size_bytes': file_size,
                'records': len(df),
                'columns': list(df.columns),
                'loaded_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'dataframe': df
            }
            
            # 更新统计信息
            self.loaded_files.append(file_info)
            self.stats['total_files'] += 1
            self.stats['total_records'] += len(df)
            self.stats['successful_loads'] += 1
            
            return file_info
            
        except Exception as e:
            self.stats['failed_loads'] += 1
            print(f"[ERROR] 文件加载失败: {filename} - {str(e)}")
            raise
    
    def load_directory(self, directory: str, pattern: str = "*") -> List[Dict[str, Any]]:
        """加载目录中的所有文件"""
        if not os.path.exists(directory):
            raise FileNotFoundError(f"目录不存在: {directory}")
        
        print(f"[INFO] 正在扫描目录: {directory}")
        
        loaded_files = []
        for filename in os.listdir(directory):
            filepath = os.path.join(directory, filename)
            
            if os.path.isfile(filepath):
                try:
                    file_info = self.load_file(filepath)
                    loaded_files.append(file_info)
                except Exception as e:
                    print(f"[WARNING] 跳过文件 {filename}: {str(e)}")
                    continue
        
        print(f"[INFO] 目录加载完成: 成功 {len(loaded_files)} 个文件, 失败 {self.stats['failed_loads']} 个文件")
        return loaded_files
    
    def validate_data(self, file_info: Dict[str, Any]) -> Dict[str, Any]:
        """验证数据质量"""
        df = file_info['dataframe']
        
        validation_results = {
            'filename': file_info['filename'],
            'total_records': len(df),
            'total_columns': len(df.columns),
            'missing_values': df.isnull().sum().sum(),
            'duplicate_records': df.duplicated().sum(),
            'data_types': df.dtypes.to_dict(),
            'column_stats': {}
        }
        
        # 计算每列的统计信息
        for column in df.columns:
            if pd.api.types.is_numeric_dtype(df[column]):
                stats = {
                    'type': 'numeric',
                    'min': df[column].min(),
                    'max': df[column].max(),
                    'mean': df[column].mean(),
                    'std': df[column].std(),
                    'missing': df[column].isnull().sum()
                }
            elif pd.api.types.is_datetime64_any_dtype(df[column]):
                stats = {
                    'type': 'datetime',
                    'min': df[column].min(),
                    'max': df[column].max(),
                    'missing': df[column].isnull().sum()
                }
            else:
                stats = {
                    'type': 'categorical',
                    'unique_values': df[column].nunique(),
                    'most_common': df[column].mode().iloc[0] if not df[column].mode().empty else None,
                    'missing': df[column].isnull().sum()
                }
            
            validation_results['column_stats'][column] = stats
        
        # 评估数据质量
        missing_percentage = validation_results['missing_values'] / (len(df) * len(df.columns)) * 100
        duplicate_percentage = validation_results['duplicate_records'] / len(df) * 100
        
        if missing_percentage < 5 and duplicate_percentage < 10:
            validation_results['quality_rating'] = '优秀'
        elif missing_percentage < 10 and duplicate_percentage < 20:
            validation_results['quality_rating'] = '良好'
        else:
            validation_results['quality_rating'] = '需要改进'
        
        validation_results['missing_percentage'] = round(missing_percentage, 2)
        validation_results['duplicate_percentage'] = round(duplicate_percentage, 2)
        
        print(f"[INFO] 数据验证完成: {file_info['filename']} - 质量评级: {validation_results['quality_rating']}")
        return validation_results
    
    def get_statistics(self) -> Dict[str, Any]:
        """获取加载统计信息"""
        return {
            '统计时间': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            '总文件数': self.stats['total_files'],
            '总记录数': self.stats['total_records'],
            '成功加载': self.stats['successful_loads'],
            '失败加载': self.stats['failed_loads'],
            '成功率': f"{(self.stats['successful_loads'] / max(self.stats['total_files'], 1)) * 100:.1f}%",
            '已加载文件': [f['filename'] for f in self.loaded_files]
        }

# 示例使用
if __name__ == "__main__":
    loader = DataLoader()
    
    # 示例: 加载单个文件
    try:
        sample_file = os.path.join(os.path.dirname(__file__), "..", "data", "sample.csv")
        file_info = loader.load_file(sample_file)
        print(f"文件信息: {file_info['filename']}, 记录数: {file_info['records']}")
        
        # 验证数据
        validation = loader.validate_data(file_info)
        print(f"数据质量: {validation['quality_rating']}")
        
        # 显示统计信息
        stats = loader.get_statistics()
        print("加载统计:", stats)
        
    except Exception as e:
        print(f"示例运行失败: {str(e)}")