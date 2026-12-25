import time

def request(name):
    print(f"{name} 开始请求")
    time.sleep(2)
    print(f"{name} 请求完成")

request("请求A")
request("请求B")
request("请求C")