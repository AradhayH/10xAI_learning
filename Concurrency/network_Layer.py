import asyncio
import random


async def fetch_raw_data(doc_id):
    print(f'raw text entry {doc_id}')
    await asyncio.sleep(random.uniform(1,3))
    print('raw text exit',doc_id)
    return f'Raw text for {doc_id}'

async def safe_call(semaphore, doc_id):

    async with semaphore:

        return await fetch_raw_data(doc_id)

