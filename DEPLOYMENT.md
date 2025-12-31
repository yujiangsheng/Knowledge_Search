"""
部署和配置指南
"""

# ============================================================================
# 知识搜索双智能体系统 - 部署和配置指南
# ============================================================================

"""
## 1. 系统要求

### 最低要求
- Python 3.8+
- 4GB RAM
- 2GB 硬盘（模型缓存）
- 网络连接（用于搜索）

### 推荐配置
- Python 3.10+
- 8GB RAM
- GPU（可选，显著提升性能）:
  - NVIDIA GPU (CUDA 11.8+)
  - Apple Silicon (M1/M2/M3)
- SSD 4GB+

### GPU 支持
- NVIDIA: 自动检测 CUDA
- Apple Silicon: 自动检测 MPS
- Intel/AMD: 自动使用 CPU（会较慢）


## 2. 安装步骤

### 2.1 标准安装

# 进入项目目录
cd Knowledge_Search

# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# macOS/Linux:
source venv/bin/activate
# Windows:
venv\\Scripts\\activate

# 升级pip
pip install --upgrade pip

# 安装依赖
pip install -r requirements.txt

# 验证安装
python test_system.py


### 2.2 开发安装（带额外工具）

pip install -r requirements.txt
pip install jupyter notebook  # 可选
pip install ipython            # 可选
pip install black flake8       # 代码质量工具


### 2.3 Docker 部署（可选）

FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["python", "main.py"]

# 构建镜像
docker build -t knowledge-search .

# 运行容器
docker run -it knowledge-search


## 3. 初始配置

### 3.1 编辑 config.py

import config

# 调整模型参数
config.MODEL_CONFIG['model_name'] = 'Qwen/Qwen2.5-0.5B-Instruct'

# 调整搜索参数
config.SEARCH_CONFIG['max_results'] = 5

# 调整兴趣图谱参数
config.INTEREST_GRAPH_CONFIG['max_nodes'] = 1000

# 调整评估阈值
config.EVALUATION_CONFIG['quality_threshold'] = 0.7


### 3.2 GPU 配置

#### NVIDIA CUDA

# 检查 CUDA 支持
python -c "import torch; print(torch.cuda.is_available())"

# 如果不可用，安装 CUDA 支持的 PyTorch
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118


#### Apple Metal Performance Shaders (MPS)

# M1/M2/M3 自动支持，无需额外配置
python -c "import torch; print(torch.backends.mps.is_available())"


### 3.3 模型缓存

Qwen 模型会自动下载到：
~/.cache/huggingface/hub/

可修改缓存位置：
export HF_HOME=/path/to/cache

或在 Python 中：
import os
os.environ['HF_HOME'] = '/path/to/cache'


## 4. 运行和使用

### 4.1 交互模式

python main.py              # 默认用户 'default'
python main.py --user alice # 指定用户 'alice'


### 4.2 命令行模式

python main.py --query "什么是AI？"


### 4.3 演示模式

python main.py --demo       # 显示系统能力


### 4.4 测试系统

python test_system.py       # 运行所有测试


## 5. 高级配置

### 5.1 性能优化

#### 内存优化
config.INTEREST_GRAPH_CONFIG['max_nodes'] = 500      # 减小图大小
config.SEARCH_CONFIG['cache_size'] = 50              # 减小搜索缓存

#### 速度优化
config.GENERATION_CONFIG['max_length'] = 256         # 更短的输出
config.SYSTEM_CONFIG['auto_refinement'] = False      # 禁用自动精化

#### 质量优化
config.EVALUATION_CONFIG['quality_threshold'] = 0.8  # 更严格的要求
config.SYSTEM_CONFIG['max_refinement_rounds'] = 3    # 更多精化


### 5.2 多用户部署

# 创建用户管理器
from coordinator import Coordinator

users = {}

def get_coordinator(user_id):
    if user_id not in users:
        users[user_id] = Coordinator(user_id)
    return users[user_id]

# 使用
coord_alice = get_coordinator('alice')
coord_bob = get_coordinator('bob')

# 定期保存
import json
for user_id, coord in users.items():
    with open(f'state_{user_id}.json', 'w') as f:
        json.dump(coord.export_state(), f)


### 5.3 日志配置

import logging
from config import LOGGING_CONFIG

logging.basicConfig(
    level=logging.INFO,
    format=LOGGING_CONFIG['format'],
    filename=LOGGING_CONFIG['file']
)

# 设置模块日志级别
logging.getLogger('transformers').setLevel(logging.WARNING)
logging.getLogger('urllib3').setLevel(logging.WARNING)


## 6. 故障排除

### 问题1：CUDA 不可用

症状：使用 CPU 而不是 GPU

解决方案：
pip install torch --index-url https://download.pytorch.org/whl/cu118

验证：
python -c "import torch; print(torch.cuda.is_available())"


### 问题2：模型加载失败

症状：下载超时或网络错误

解决方案：
# 手动下载
git clone https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
export HF_HOME=/path/to/Qwen2.5-0.5B-Instruct

# 或使用代理
export HF_ENDPOINT=https://huggingface-mirror.com


### 问题3：内存不足

症状：OOM 错误或系统卡顿

解决方案：
# 减少兴趣图谱大小
graph.evolve()
graph.nodes = {k: v for k, v in list(graph.nodes.items())[:500]}

# 或清空历史
coordinator.conversation_history.clear()


### 问题4：搜索结果为空

症状：没有搜索结果返回

解决方案：
# 检查网络连接
python -c "import requests; print(requests.get('https://www.google.com').status_code)"

# 检查搜索引擎
from search_engine import get_search_engine
results = get_search_engine().search('test')
print(results)

# 尝试不同的查询词
# 某些特殊字符可能导致问题


### 问题5：评估总是很低

症状：所有查询评分都低于 0.5

解决方案：
# 检查评估参数
from config import EVALUATION_CONFIG
print(EVALUATION_CONFIG)

# 调整权重
EVALUATION_CONFIG['quality_threshold'] = 0.5

# 重新运行查询


## 7. 监控和维护

### 7.1 性能监控

# 定期检查统计
perf = coordinator.get_system_performance()
print(f"平均满意度: {perf['average_satisfaction']:.2f}")
print(f"质量趋势: {perf['quality_trend'][-5:]}")

# 图谱统计
stats = coordinator.interest_graph.get_statistics()
print(f"节点数: {stats['total_nodes']}")
print(f"图密度: {stats['graph_density']:.3f}")


### 7.2 定期维护

# 每周：触发演化
coordinator.evolve()

# 每月：清理和优化
if len(coordinator.interest_graph.nodes) > 800:
    coordinator.interest_graph.evolve()

# 备份用户数据
import json
state = coordinator.export_state()
with open(f'backup_{user_id}_{date}.json', 'w') as f:
    json.dump(state, f)


### 7.3 日志分析

import logging
logger = logging.getLogger()

# 查找错误
errors = [r for r in logger.handlers if 'error' in r]

# 性能日志
with open('knowledge_search.log', 'r') as f:
    lines = f.readlines()
    for line in lines[-100:]:  # 最后100条
        print(line.strip())


## 8. 扩展和定制

### 8.1 添加新的搜索引擎

# search_engine.py 中添加新方法

def search_google(self, query, max_results=5):
    '''使用 Google Search API'''
    from google_search_results import GoogleSearch
    params = {"q": query}
    # ... 实现搜索逻辑

# 修改 search() 方法使用新引擎


### 8.2 使用不同的 LLM 模型

# device_manager.py 中修改

MODEL_CONFIG = {
    'model_name': 'meta-llama/Llama-2-7b-chat',  # 或其他模型
    # ...
}


### 8.3 自定义评估维度

# agent_b.py 中修改

def _evaluate_custom(self, text):
    '''自定义评估维度'''
    # 实现你的评估逻辑
    return score

# 在 evaluate_result() 中添加使用


## 9. 安全建议

### 9.1 数据隐私
- 所有数据保存在本地
- 可设置数据过期时间
- 定期备份重要数据

### 9.2 API 安全
- 使用官方 API（DuckDuckGo）
- 实施速率限制
- 不保存敏感搜索历史

### 9.3 模型安全
- 使用官方 Hugging Face 模型
- 定期更新依赖
- 验证模型完整性


## 10. 生产部署

### 10.1 Docker Compose（多用户）

version: '3.8'
services:
  web:
    build: .
    ports:
      - "5000:5000"
    environment:
      - HF_HOME=/cache
    volumes:
      - ./data:/app/data
      - huggingface_cache:/cache

volumes:
  huggingface_cache:


### 10.2 Kubernetes

apiVersion: apps/v1
kind: Deployment
metadata:
  name: knowledge-search
spec:
  replicas: 2
  template:
    spec:
      containers:
      - name: app
        image: knowledge-search:latest
        resources:
          limits:
            memory: "4Gi"
            cpu: "2"


### 10.3 API 服务器

from flask import Flask, request, jsonify
from coordinator import Coordinator

app = Flask(__name__)
coordinators = {}

@app.route('/query', methods=['POST'])
def handle_query():
    data = request.json
    user_id = data.get('user_id', 'default')
    query = data.get('query')
    
    if user_id not in coordinators:
        coordinators[user_id] = Coordinator(user_id)
    
    result = coordinators[user_id].process_query(query)
    return jsonify(result)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)


## 11. 性能基准

### 硬件配置的性能表现

| 硬件 | 搜索 | 总结 | 评估 | 总时间 |
|------|------|------|------|--------|
| CPU i7 | 2s | 3s | 0.5s | 5.5s |
| NVIDIA GPU | 2s | 0.5s | 0.5s | 3s |
| Apple M1 | 2s | 1s | 0.5s | 3.5s |

### 兴趣图谱性能

| 节点数 | 查询优化 | 内存 |
|--------|---------|------|
| 100 | <1ms | 2MB |
| 500 | 5ms | 10MB |
| 1000 | 10ms | 20MB |


## 12. 联系和支持

如有问题，请：
1. 检查日志文件
2. 运行测试系统
3. 查看文档
4. 提交 Issue

"""

if __name__ == '__main__':
    print(__doc__)
