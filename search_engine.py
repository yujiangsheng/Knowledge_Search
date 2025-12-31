"""
搜索引擎集成模块 - 网络搜索和内容提取

此模块提供统一的搜索接口，支持多个搜索源。
特性：
  - 搜索缓存：避免重复查询相同内容
  - 速率限制：自动控制请求频率，避免被限制
  - 网页内容提取：可获取搜索结果对应网页的文本内容
  - 错误处理：优雅处理网络异常和超时

使用示例：
    engine = SearchEngine()
    results = engine.search("Python编程", max_results=5)
    for result in results:
        print(result['title'])
        print(result['snippet'])
"""
import requests
from typing import List, Dict, Any
import logging
import time
from bs4 import BeautifulSoup

# 导入搜索库 - 支持新版本 ddgs 和旧版本 duckduckgo_search
try:
    from ddgs import DDGS
except ImportError:
    try:
        from duckduckgo_search import DDGS
    except ImportError:
        DDGS = None

logger = logging.getLogger(__name__)


class SearchEngine:
    """搜索引擎集成类
    
    这个类提供了统一的搜索接口，使用DuckDuckGo作为搜索源。
    它包含智能缓存、速率限制和网页内容提取功能。
    
    属性：
        ddgs (DDGS): DuckDuckGo搜索对象
        cache (dict): 搜索结果缓存字典
        last_search_time (float): 上次搜索的时间戳
        min_interval (float): 最小请求间隔（秒）
    """
    
    def __init__(self):
        """初始化搜索引擎
        
        创建DuckDuckGo搜索对象，初始化缓存和速率限制参数。
        """
        if DDGS is None:
            raise ImportError("请安装 ddgs 或 duckduckgo-search: pip install ddgs")
        self.ddgs = DDGS()  # DuckDuckGo搜索对象
        self.cache = {}  # 搜索结果缓存
        self.last_search_time = 0  # 上次搜索时间戳
        self.min_interval = 1  # 最小请求间隔（秒）
    
    def search_duckduckgo(self, query: str, max_results: int = 5) -> List[Dict[str, str]]:
        """使用DuckDuckGo搜索引擎执行搜索
        
        这个方法实现了对DuckDuckGo搜索API的调用，包含：
        - 速率限制：确保请求间隔不小于min_interval
        - 结果统一化：将DuckDuckGo返回的结果转换为统一格式
        - 错误处理：捕获并记录搜索过程中的异常
        
        Args:
            query (str): 搜索关键词，如 "Python编程最佳实践"
            max_results (int): 最大返回结果数，默认为5条
        
        Returns:
            List[Dict[str, str]]: 搜索结果列表，每个结果包含：
                - title: 网页标题
                - url: 网页链接
                - snippet: 搜索结果摘要
                - source: 搜索源（'DuckDuckGo'）
        
        例子：
            >>> engine = SearchEngine()
            >>> results = engine.search_duckduckgo("机器学习", 3)
            >>> for r in results:
            ...     print(f"{r['title']}: {r['url']}")
        """
        try:
            # 实施速率限制：确保两次请求之间间隔足够长
            # 这样可以避免被搜索引擎识别为机器人并被限制
            elapsed = time.time() - self.last_search_time
            if elapsed < self.min_interval:
                time.sleep(self.min_interval - elapsed)
            
            # 执行搜索查询
            results = []
            for result in self.ddgs.text(query, max_results=max_results):
                results.append({
                    'title': result.get('title', ''),      # 页面标题
                    'url': result.get('href', ''),         # 页面URL
                    'snippet': result.get('body', ''),     # 搜索摘要
                    'source': 'DuckDuckGo'                 # 搜索源标记
                })
            
            # 更新上次搜索时间
            self.last_search_time = time.time()
            logger.info(f"✅ 搜索成功: '{query}' (获得 {len(results)} 条结果)")
            return results
        
        except Exception as e:
            logger.error(f"❌ 搜索失败: {e}")
            return []
    
    def search(self, query: str, max_results: int = 5) -> List[Dict[str, str]]:
        """执行搜索（具有智能缓存）
        
        这是主要的搜索入口点。它会：
        1. 先检查缓存中是否有相同的查询结果
        2. 如果有缓存，直接返回缓存结果（快速）
        3. 如果没有缓存，执行新的搜索并缓存结果
        
        缓存的优势：
        - 避免重复的网络请求
        - 显著加快相同查询的响应时间
        - 减少对搜索引擎API的压力
        
        Args:
            query (str): 搜索关键词
            max_results (int): 最大返回结果数，默认为5
        
        Returns:
            List[Dict[str, str]]: 搜索结果列表
        
        例子：
            >>> results = engine.search("Python教程")
            >>> results2 = engine.search("Python教程")  # 直接使用缓存
        """
        # 生成缓存键：结合查询和结果数量
        cache_key = f"{query}_{max_results}"
        
        # 检查缓存：如果之前搜索过相同的查询，直接返回缓存结果
        if cache_key in self.cache:
            logger.info(f"💾 从缓存获取: '{query}' (避免重复搜索)")
            return self.cache[cache_key]
        
        # 执行新搜索
        results = self.search_duckduckgo(query, max_results)
        
        # 缓存结果以供后续使用
        self.cache[cache_key] = results
        
        return results
    
    def get_page_content(self, url: str) -> str:
        """从URL获取网页的文本内容
        
        这个方法会：
        1. 发送HTTP请求获取网页HTML
        2. 使用BeautifulSoup解析HTML
        3. 移除脚本和样式元素
        4. 提取纯文本内容
        5. 清理多余的空白和换行
        
        参数：
            url (str): 要爬取的网页URL
        
        返回：
            str: 提取的文本内容，最多2000字符。
                 如果获取失败，返回空字符串。
        
        注意：
            - 网络请求超时时间为10秒
            - 返回的文本长度被限制为2000字符
            - 自动处理UTF-8编码
            - User-Agent已设置，避免被识别为爬虫
        
        例子：
            >>> content = engine.get_page_content("https://example.com")
            >>> print(len(content), "字符")
        """
        try:
            # 设置请求头，伪装为浏览器避免被拒绝
            headers = {
                'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
            }
            
            # 发送HTTP请求获取网页内容
            # 禁用SSL验证以处理某些网站的SSL证书问题
            try:
                response = requests.get(url, headers=headers, timeout=10, verify=True)
            except requests.exceptions.SSLError:
                # 如果SSL验证失败，尝试禁用SSL验证
                logger.warning(f"⚠️  SSL验证失败，尝试禁用SSL: {url}")
                response = requests.get(url, headers=headers, timeout=10, verify=False)
            
            response.encoding = 'utf-8'  # 设置编码为UTF-8
            
            # 使用BeautifulSoup解析HTML
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # 移除脚本和样式元素，这些对内容提取没有用处
            for script in soup(["script", "style"]):
                script.decompose()
            
            # 提取所有文本
            text = soup.get_text()
            
            # 清理多余的空白和换行符
            lines = (line.strip() for line in text.splitlines())
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            text = ' '.join(chunk for chunk in chunks if chunk)
            
            logger.info(f"✅ 页面内容提取成功: {len(text)} 字符")
            return text[:2000]  # 限制长度为2000字符以控制内存使用
        
        except requests.exceptions.Timeout:
            logger.warning(f"⚠️  获取页面内容超时（10秒）: {url}")
            return ""
        except requests.exceptions.ConnectionError:
            logger.warning(f"⚠️  网络连接错误: {url}")
            return ""
        except Exception as e:
            logger.error(f"❌ 获取页面内容失败: {url} - {e}")
            return ""


# 全局搜索引擎实例（单例模式）
_search_engine = None


def get_search_engine() -> SearchEngine:
    """获取全局搜索引擎实例（单例）
    
    这个函数实现了单例模式，确保整个应用中只有一个SearchEngine实例。
    这样可以共享缓存和速率限制状态。
    
    Returns:
        SearchEngine: 全局搜索引擎实例
    
    例子：
        >>> engine = get_search_engine()
        >>> results = engine.search("Python")
    """
    global _search_engine
    if _search_engine is None:
        _search_engine = SearchEngine()
        logger.info("🌍 搜索引擎已初始化")
    return _search_engine
