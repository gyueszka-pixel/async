import sys
import asyncio
import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s:%(message)s")


async def process_number(n):
    logging.info(f"Feldolgozás: {n}")
    await asyncio.sleep(1)
    return n * 2


async def main():
    logging.info("Program elindult")

    numbers = []

    for arg in sys.argv[1:]:
        try:
            num = int(arg)
            numbers.append(num)
        except ValueError:
            logging.error(f"Nem szám: {arg}")


    tasks = [process_number(n) for n in numbers]
    results = await asyncio.gather(*tasks)

    print(f"Eredmények: {results}")


if __name__ == "__main__":
    asyncio.run(main())