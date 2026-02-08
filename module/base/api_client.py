# module/base/api_client.py
"""
API 客户端模块 - 已禁用
所有数据上报功能已被禁用，此文件仅作为空桩保留以维持项目架构完整性
"""

class ApiClient:
    """API客户端 - 所有功能已禁用"""
    
    @classmethod
    def submit_bug_log(cls, content: str, log_type: str = 'warning', enabled: bool = True):
        """Bug日志上报 - 已禁用"""
        if not enabled:
            return
        # 功能已禁用，不执行任何操作
    
    @classmethod
    def submit_cl1_data(cls, data: dict, timeout: int = 10):
        """CL1数据上报 - 已禁用"""
        # 功能已禁用，不执行任何操作
        pass
    
    @classmethod
    def get_announcement(cls, timeout: int = 10, current_id: int = None):
        """获取公告 - 已禁用"""
        # 功能已禁用，不执行任何操作
        return None
