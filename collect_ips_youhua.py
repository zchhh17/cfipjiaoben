# 原版来自haogege8888/cfipcaiji，此为chatgpt优化版本，只会手动运行抓取。
import requests
import re
import os
import time
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# 目标URL列表
urls = [
    'https://ip.164746.xyz', 
    'https://ip.haogege.xyz/',
    'https://cf.090227.xyz',
    'https://ct.090227.xyz',
    'https://cmcc.090227.xyz',    
    'https://cf.vvhan.com',
    'https://stock.hostmonit.com/CloudFlareYes', 
    'https://api.uouin.com/cloudflare.html',
    'https://addressesapi.090227.xyz/CloudFlareYes',
    'https://addressesapi.090227.xyz/ip.164746.xyz',
    'https://ipdb.api.030101.xyz/?type=cfv4;proxy',
    'https://ipdb.api.030101.xyz/?type=bestcf&country=true',
    'https://ipdb.api.030101.xyz/?type=bestproxy&country=true',
    'https://www.wetest.vip/page/edgeone/address_v4.html',
    'https://www.wetest.vip/page/cloudfront/address_v4.html',
    'https://www.wetest.vip/page/cloudflare/address_v4.html'
]

# 正则表达式用于匹配IP地址
ip_pattern = r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b'

# 检查ip.txt文件是否存在,如果存在则删除它
if os.path.exists('ip.txt'):
    os.remove('ip.txt')

# 使用集合存储IP地址实现自动去重
unique_ips = set()

# 创建一个会自动重试的requests session
session = requests.Session()
retries = Retry(total=3, backoff_factor=0.3, status_forcelist=[500, 502, 503, 504])
session.mount('http://', HTTPAdapter(max_retries=retries))
session.mount('https://', HTTPAdapter(max_retries=retries))

# 自定义请求头，避免被某些网站屏蔽
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.36'
}

def fetch_ips():
    """
    手动运行时抓取IP地址并保存到文件
    """
    global unique_ips
    for url in urls:
        try:
            # 发送HTTP请求获取网页内容
            response = session.get(url, timeout=5, headers=headers)
            
            # 确保请求成功
            if response.status_code == 200:
                # 获取网页的文本内容
                html_content = response.text
                
                # 使用正则表达式查找IP地址
                ip_matches = re.findall(ip_pattern, html_content, re.IGNORECASE)
                
                # 将找到的IP添加到集合中（自动去重）
                unique_ips.update(ip_matches)
            else:
                print(f'请求 {url} 返回了状态码 {response.status_code}')
        except requests.exceptions.RequestException as e:
            print(f'请求 {url} 失败: {e}')
            continue
        
        # 为了避免过快发送请求导致被封禁，加入间隔时间
        time.sleep(1)

    # 将去重后的IP地址按数字顺序排序后写入文件
    if unique_ips:
        # 按IP地址的数字顺序排序（非字符串顺序）
        sorted_ips = sorted(unique_ips, key=lambda ip: [int(part) for part in ip.split('.')])
        
        with open('ip.txt', 'w') as file:
            for ip in sorted_ips:
                file.write(ip + '\n')
        print(f'已保存 {len(sorted_ips)} 个唯一IP地址到ip.txt文件。')
    else:
        print('未找到有效的IP地址。')

# 手动调用此函数进行抓取
if __name__ == "__main__":
    fetch_ips()
