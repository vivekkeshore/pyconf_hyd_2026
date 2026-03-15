from concurrent_helper import count_words
import time

from concurrent.futures import ThreadPoolExecutor

# Multithreading
start = time.time()
with ThreadPoolExecutor(max_workers=2) as executor:
	futures = [
		executor.submit(count_words, "file1.txt", "apple"),
		executor.submit(count_words, "file2.txt", "orange")
	]
	results = [future.result() for future in futures]
end = time.time()

print(
	f"Multithreading (Thread Pool Executor): \n"
	f"Count - Apple, Orange - {results}\n"
	f"Time Taken - {time.time() - start:.2f}s"
)
