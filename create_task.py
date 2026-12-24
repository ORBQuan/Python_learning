import asyncio

async def task_a():
    print("A 开始")
    await asyncio.sleep(2)
    print("A 结束")

async def task_b():
    print("B 开始")
    await asyncio.sleep(2)
    print("B 结束")

async def main():
    t1 = asyncio.create_task(task_a())
    t2 = asyncio.create_task(task_b())

    await t1
    await t2

asyncio.run(main())