import time
async def foo():
	time.sleep(5)
	print("this is foo")


async def bar():
	print("this is bar")


async def main():
	await foo()
	await bar()

if __name__ == "__main__":
	import asyncio
	asyncio.run(main())
