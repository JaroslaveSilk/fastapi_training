from fastapi import FastAPI, Query
from typing import Optional, Annotated

app = FastAPI()


@app.get('/price-tag')
async def get_price_tag(
        name: Annotated[str, Query(min_length=2)],
        original_price: Annotated[float, Query(ge=1, le=1000)],
        discount: Annotated[float | None, Query(ge=10, le=99)] = None
) -> dict[str, str | str, float]:
    if len(name) > 25:
        name = name[:21] + '...'
    new_price = original_price
    if discount:
        new_price = original_price * (1 - (discount / 100))
    return {
        'name': name,
        'original_price': original_price,
        'new_price': new_price
    }
    


from typing import Annotated

from fastapi import FastAPI, Query

app = FastAPI()


@app.get('/price-tag')
async def get_price_tag(
        name: Annotated[str, Query(min_length=2)],
        original_price: Annotated[float, Query(ge=1.0, le=1000.0)],
        discount: Annotated[float | None, Query(ge=10.0, le=99.0)] = None,
) -> dict:
    max_allowed_length = 22
    if len(name) > max_allowed_length:
        name = f'{name[:max_allowed_length]}...'
    new_price = original_price
    if discount is not None:
        multiplier = (100 - discount) / 100
        new_price = round(new_price * multiplier, 2)

    return {
        'name': name,
        'original_price': original_price,
        'new_price': new_price,
    }


if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app)