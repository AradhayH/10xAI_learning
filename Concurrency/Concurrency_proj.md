15-july-2026

Project: The Synthetic Data Pipeline
The Scenario:
You are building a pipeline to prepare training data for a new LLM. You need to download raw text from an API, run a heavy CPU-intensive tokenization/cleaning process on it, and then save it to a slow, legacy synchronous database.

Step 1: The Network Layer (asyncio + Semaphore)
The Task: Write an async def fetch_raw_data(doc_id) function. It should simulate an API call by using asyncio.sleep(random.uniform(1, 3)) and then return a fake string like "Raw text for document X".

The Constraint: You need to fetch 20 documents in total. However, the "API" has a strict rate limit. You must use an asyncio.Semaphore to ensure no more than 5 requests are happening at the exact same time.

Step 2: The CPU Layer (Multiprocessing)
The Task: Write a standard, synchronous function called heavy_text_cleaner(text).

The Constraint: Simulate heavy CPU work. Do not use time.sleep()! Instead, write a loop that crunches numbers (e.g., calculates the sum of squares up to 5,000,000) before returning the text in uppercase.

Step 3: The Legacy I/O Layer (Threading)
The Task: Write a standard, synchronous function called save_to_legacy_db(cleaned_text).

The Constraint: Simulate a slow, blocking database connection using time.sleep(1.5). Have it print a success message.

Step 4: The Grand Orchestrator (run_in_executor)
The Task: Write an async def main() function that ties it all together.

The Flow:

Use asyncio.gather and your Semaphore to fetch all 20 documents concurrently.

Once you have the 20 raw strings, set up a ProcessPoolExecutor and a ThreadPoolExecutor.

Loop through your raw strings. For each one, use loop.run_in_executor to send it to the Process Pool for cleaning.

Wait for the clean result, and then immediately use loop.run_in_executor to send the cleaned text to the Thread Pool for saving.