"""
设备管理和模型加载模块
支持GPU、MPS、CPU优先级检测
"""
import torch
from typing import Dict, Any
import logging

logger = logging.getLogger(__name__)


class DeviceManager:
    """设备管理器，按优先级检测可用设备"""
    
    DEVICE_PRIORITY = ['cuda', 'mps', 'cpu']  # GPU > MPS > CPU
    
    def __init__(self):
        self.device = self._detect_device()
        self.device_name = self._get_device_name()
        logger.info(f"使用设备: {self.device_name} ({self.device})")
    
    def _detect_device(self) -> str:
        """按优先级检测可用设备"""
        if torch.cuda.is_available():
            logger.info("检测到GPU设备")
            return 'cuda'
        elif torch.backends.mps.is_available():
            logger.info("检测到MPS设备")
            return 'mps'
        else:
            logger.info("使用CPU设备")
            return 'cpu'
    
    def _get_device_name(self) -> str:
        """获取设备名称"""
        if self.device == 'cuda':
            return f"NVIDIA {torch.cuda.get_device_name(0)}"
        elif self.device == 'mps':
            return "Apple Metal Performance Shaders"
        else:
            return "CPU"
    
    def get_device(self) -> torch.device:
        """返回PyTorch device对象"""
        return torch.device(self.device)
    
    def get_device_info(self) -> Dict[str, Any]:
        """获取设备详细信息"""
        info = {
            'device_type': self.device,
            'device_name': self.device_name,
        }
        
        if self.device == 'cuda':
            info['gpu_count'] = torch.cuda.device_count()
            info['gpu_memory_total'] = torch.cuda.get_device_properties(0).total_memory / 1e9  # GB
            info['gpu_memory_cached'] = torch.cuda.memory_reserved(0) / 1e9  # GB
        
        return info


class ModelManager:
    """模型管理器，处理Qwen模型的加载和推理"""
    
    def __init__(self, model_name: str = "Qwen/Qwen2.5-0.5B-Instruct", device_manager: DeviceManager = None):
        """
        初始化模型管理器
        
        Args:
            model_name: 模型名称（Hugging Face）
            device_manager: 设备管理器实例
        """
        self.model_name = model_name
        self.device_manager = device_manager or DeviceManager()
        self.model = None
        self.tokenizer = None
        self._load_model()
    
    def _load_model(self):
        """加载Qwen模型和tokenizer"""
        try:
            from transformers import AutoTokenizer, AutoModelForCausalLM
            
            logger.info(f"加载模型: {self.model_name}")
            
            # 加载tokenizer
            self.tokenizer = AutoTokenizer.from_pretrained(
                self.model_name,
                trust_remote_code=True
            )
            
            # 加载模型
            self.model = AutoModelForCausalLM.from_pretrained(
                self.model_name,
                torch_dtype=torch.float32,
                device_map=self.device_manager.get_device(),
                trust_remote_code=True
            )
            
            self.model.eval()
            logger.info(f"模型加载成功")
            
        except Exception as e:
            logger.error(f"模型加载失败: {e}")
            raise
    
    def generate(self, 
                 prompt: str, 
                 max_length: int = 512,
                 temperature: float = 0.7,
                 top_p: float = 0.9) -> str:
        """
        使用模型生成文本
        
        Args:
            prompt: 输入提示
            max_length: 最大生成长度（仅作为兼容参数，实际使用 max_new_tokens）
            temperature: 温度参数
            top_p: top-p采样参数
        
        Returns:
            生成的文本
        """
        try:
            inputs = self.tokenizer(prompt, return_tensors='pt')
            inputs = {k: v.to(self.device_manager.get_device()) for k, v in inputs.items()}
            
            # 计算可用的新tokens数（总长度 - 输入长度）
            input_length = inputs['input_ids'].shape[1]
            max_new_tokens = max(100, max_length - input_length) if max_length > input_length else 100
            
            with torch.no_grad():
                outputs = self.model.generate(
                    **inputs,
                    max_new_tokens=max_new_tokens,  # 使用 max_new_tokens 而不是 max_length
                    temperature=temperature,
                    top_p=top_p,
                    do_sample=True,
                    eos_token_id=self.tokenizer.eos_token_id,
                    pad_token_id=self.tokenizer.pad_token_id
                )
            
            response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
            return response[len(prompt):].strip()
        
        except Exception as e:
            logger.error(f"文本生成失败: {e}")
            raise
    
    def summarize(self, 
                  text: str, 
                  max_length: int = 256,
                  min_length: int = 50) -> str:
        """
        总结文本
        
        Args:
            text: 要总结的文本
            max_length: 最大摘要长度
            min_length: 最小摘要长度
        
        Returns:
            总结结果
        """
        prompt = f"""请用简洁的语言总结以下内容，提取关键信息：

{text}

总结："""
        
        return self.generate(
            prompt,
            max_length=max_length,
            temperature=0.5
        )


# 全局实例
_device_manager = None
_model_manager = None


def get_device_manager() -> DeviceManager:
    """获取全局设备管理器实例"""
    global _device_manager
    if _device_manager is None:
        _device_manager = DeviceManager()
    return _device_manager


def get_model_manager() -> ModelManager:
    """获取全局模型管理器实例"""
    global _model_manager
    if _model_manager is None:
        dm = get_device_manager()
        _model_manager = ModelManager(device_manager=dm)
    return _model_manager
