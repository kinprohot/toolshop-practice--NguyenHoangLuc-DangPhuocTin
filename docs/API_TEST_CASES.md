# Member B API test cases

These cases were selected from the Toolshop Swagger UI at `https://api.practicesoftwaretesting.com/api/documentation` and linked OpenAPI document `https://api.practicesoftwaretesting.com/docs?api-docs.json`. The spec lists `GET /products`, `GET /products/{productId}`, `GET /products/search`, `POST /users/register`, `GET /users/me`, and cart operations (`POST /carts`, `POST /carts/{id}`, `GET /carts/{cartId}`). They use Playwright `APIRequestContext` through the shared `api` fixture; tests do not use `requests`.

| Test ID | Method and endpoint | Input | Auth | Expected response |
|---|---|---|---|---|
| API-B-01 | `GET /products?page=1` | Page 1 | None | 200; pagination object and non-empty product list with typed id, name, and positive price |
| API-B-02 | `GET /products/{id}` | ID selected from the product list | None | 200; matching product id and name, positive numeric price |
| API-B-03 | `GET /products/search?q={term}` | Terms from `data/search_keywords.json` | None | 200; JSON list of product names matching the case term |
| API-B-04 | `GET /products/999999999` | Non-existent numeric product id | None | 404; non-empty JSON error body |
| API-B-05 | `POST /users/register` | Empty JSON object | None | 422; field errors for email and password |
| API-B-06 | `GET /users/me` | No authorization header | None | 401; JSON error body |
| API-B-07 | `GET /users/me` | No body | Bearer token from fixture-created user | 200; profile id and email match that user |

## Environment differences recorded for verification

- PROD accepts registration with a nested `address` object; BUGGY uses the legacy flat address fields. The shared fixture handles the existing schema fallback, and no fixture code is changed by Member B.
- BUGGY uses hash routes (`/#/`) and stores its token in `sessionStorage`; UI authentication-state reuse needs separate verification from PROD.
- BUGGY does not expose `/carts`; the cart API case skips only on that known environment. This is an environment limitation, not a product bug.
- The OpenAPI spec declares list/search also as `QUERY` operations; tests use the documented ordinary `GET` variants exposed on PROD and call those methods directly.
- Cart operations are documented by Swagger, but `POST /carts` timed out on the PROD run. No cart API test is kept as a required case until that endpoint can be verified; UI cart tests cover the shopping cart flow meanwhile.
- Product catalogue IDs, quantities and available products may differ by environment. Tests select a product from the live response instead of assuming a fixed ID.
- Search-result correctness is asserted against the keyword. A failing BUGGY result is reported only after a direct response and test output confirm it.
