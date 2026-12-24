import asyncio, time
# 关键字 async 定义一个异步函数，调用它不代表立即执行
async def request(name):
    print(f"{name} 开始请求")
    # 关键字 await 等待这个异步操作完成，在等待期间主动交出执行权，让事件循环去执行其他可以运行的协程
    await asyncio.sleep(2)
    print(f"{name} 请求完成")

async def main():
    # asyncio.run()	    启动事件循环并运行协程
    # syncio.sleep()	异步等待，不阻塞事件循环
    # asyncio.gather()	并发运行多个可等待对象
    await asyncio.gather(
        request("请求A"),
        request("请求B"),
        request("请求C"),
    )

asyncio.run(main())

# 同步阻塞	         异步非阻塞
# time.sleep()	    asyncio.sleep()
# requests.get()	httpx.AsyncClient.get()
# 同步文件操作	     异步文件操作库