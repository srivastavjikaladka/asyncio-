import asyncio

print("SCRIPT STARTED")  # <- sync print (must show)

async def brew(name):
    print(f"Brewing {name}")
    await asyncio.sleep(2)
    print(f"{name} is ready")

async def main():
    print("MAIN STARTED")  # <- must show
    await asyncio.gather(
        brew("Latte"),
        brew("Cappuccino")
    )
    print("MAIN FINISHED")

asyncio.run(main())
