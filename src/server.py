from fastapi import FastAPI, HTTPException
from fastapi.responses import Response
from fastapi.staticfiles import StaticFiles
from rio_tiler.io import COGReader
from rio_tiler.errors import TileOutsideBounds

app = FastAPI()

COG_URL = "data/cog_containers.tif"

@app.get("/tiles/{z}/{x}/{y}.png")
async def tile(z: int, x: int, y: int):
    try:
        with COGReader(COG_URL) as cog:
            img = cog.tile(x, y, z)
            content = img.render(img_format="PNG")
        return Response(content, media_type="image/png")
    except TileOutsideBounds:
        raise HTTPException(status_code=404, detail="Tile outside bounds")

app.mount("/", StaticFiles(directory="static", html=True), name="static")