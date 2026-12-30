import asyncio
async def ok():
    return "ok"

async def bad():
    raise ValueError("boom")

async def main():
    r = await asyncio.gather(ok(), bad(), return_exceptions=True)
    print(r)
    print(r[1] == "boom")

asyncio.run(main())
