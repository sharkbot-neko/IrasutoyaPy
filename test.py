import asyncio

import irasutoya

client = irasutoya.IrasutoyaClient()

async def main():
    path = client.get_url_path("https://www.irasutoya.com/2026/07/blog-post.html")

    print(path)

    irasuto = await client.fetch_irasuto(path)

    print(irasuto.title)
    print(irasuto.postdate)
    for irasutoData in irasuto.irasutos:
        print(f"{irasutoData.alt}: {irasutoData.url}")
    print(irasuto.irasutos_count)

asyncio.run(main())