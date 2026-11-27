import asyncio

import irasutoya

client = irasutoya.IrasutoyaClient()

async def main():
    irasuto = await client.fetch_irasuto("/2013/02/50.html")

    print(irasuto.title)
    print(irasuto.postdate)
    for irasutoData in irasuto.irasutos:
        print(f"{irasutoData.alt}: {irasutoData.url}")
    print(irasuto.irasutos_count)

asyncio.run(main())