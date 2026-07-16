import asyncio
from loguru import logger
async def run_single_item(validated_val, semaphore):
    async with semaphore:
        logger.info(f"Worker STARTING item ID: {validated_val.id}")
        await asyncio.sleep(1)
        logger.info(f"Worker FINISHED item ID: {validated_val.id}")
async def process_all_items(validated_val):
    semaphore = asyncio.Semaphore(3)
    tasks = [run_single_item(val, semaphore) for val in validated_val]
    await asyncio.gather(*tasks)
    