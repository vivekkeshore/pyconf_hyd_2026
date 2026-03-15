from concurrent_helper import count_words
import time

from concurrent import interpreters

start = time.time()
interpreter_1 = interpreters.create()
interpreter_2 = interpreters.create()

apple_count = interpreter_1.call(count_words, "file1.txt", "apple")
orange_count = interpreter_2.call(count_words, "file2.txt", "orange")
print(
	f"Subinterpreters: \n"
	f"Task 1 - Apple Count {apple_count} in file1 \n"
	f"Task 2 - Orange Count {orange_count} in file2 "
)
end = time.time()
print(f"Time Taken - {time.time() - start:.2f}s")

