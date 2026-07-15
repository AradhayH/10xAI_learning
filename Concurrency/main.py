import asyncio
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
import network_Layer, cpu_Layer, legacy_Layer

async def main():
    max_calls = 5
    semaphore = asyncio.Semaphore(max_calls)

    tasks = [network_Layer.safe_call(semaphore, pid) for pid in range(1,20)]

    results = await asyncio.gather(*tasks)

    threadPool = ThreadPoolExecutor(max_workers=3)
    processPool = ProcessPoolExecutor(max_workers=2)
    loop = asyncio.get_running_loop()
    cpu_task = [loop.run_in_executor(processPool, cpu_Layer.heavy_text_cleaner, single_text) for single_text in results]
    clean_text = await asyncio.gather(*cpu_task)
    db_task = [loop.run_in_executor(threadPool, legacy_Layer.save_to_legacy_db,clean) for clean in clean_text]
    save_text = await asyncio.gather(*db_task)

    print(f'Saved text {save_text}')

if __name__ == '__main__':
    asyncio.run(main())