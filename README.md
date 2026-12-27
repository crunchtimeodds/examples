# Examples using the CrunchtimeOdds API

Site: https://crunchtimeodds.com

Quickstart: `curl -X GET https://crunchtimeodds.com/api/health`

#### Low-latency odds API for prediction markets, from the data infrastructure the CrunchtimeOdds market making fund trades on.

The Crunchtime API serves consistent, real-time odds from a select set of sustainable (mostly peer-to-peer) exchanges and prediction markets. Every team, game and position maps to one canonical ID across sites, and markets are matched only when their settlement rules align. It features robust request handlers with consistent responses and powerful request routing, with fast response times to provide users with a seamless experience.

Every plan has the same endpoints and differs only by its monthly request quota: each call to a protected `/api/v1` endpoint uses one request (`/api/health` is free). Once the monthly quota is used up, calls return `429 Too Many Requests` until it resets or you [upgrade your plan](https://crunchtimeodds.com/plans); a missing or invalid key returns `401`. Execution-ready payloads and a WebSocket-as-a-service feed are coming soon; [register your interest](https://crunchtimeodds.com/interest).

[Create an account](https://crunchtimeodds.com/account?register=true) to get started and receive your API key via email for free. You can then login to your account dashboard to view and manage access to our products. The Crunchtime API uses API keys to authenticate requests. We authenticate your private API key using the `x-api-key` request header. Any request to authorized endpoints that doesn't include an API key will return an error.

Explore the [API documentation](https://crunchtimeodds.com/api-docs) and try endpoints in the [API spec](https://crunchtimeodds.com/api-spec) for more details.

| Endpoint | Description |
| --- | --- |
| `GET /api/health` | API health and version (no API key) |
| `GET /api/v1/teams` | Teams |
| `GET /api/v1/sites` | Sites |
| `GET /api/v1/positions` | Position types (e.g. `nba-moneyline`, `nba-point-spread`, `nba-total-points-over`) |
| `GET /api/v1/game_ids?page=` | Game ids, most recent start time first |
| `GET /api/v1/game?game_id=` | Game details |
| `GET /api/v1/markets?game_id=&site_id=&position_id=&page=` | Market odds updates (decimal odds), newest first; all filters optional |

Paginated endpoints return 10 items per call, and `page` is the item offset (`0`, `10`, `20`, ...).

## Setup

```bash
git clone https://github.com/crunchtimeodds/examples.git
cd examples
pip3 install -r requirements.txt
```

The `.env.example` file contains credentials, etc. needed to run code. Supply these values and rename `.env.example` to `.env` to get started.

## Run Live Odds

```bash
python3 explore.py
```

The `explore.py` script requests the helper endpoints, then the latest market updates overall and for the first few games, printing decimal and American odds. One run uses 12 requests from your monthly quota. Visit the documentation for details on every endpoint. Stay tuned for more examples coming soon!

Example console output format (values illustrative):

```bash
[HEALTH] {'status': 'ok', 'version': '0.2.7'}
[TEAMS] ... teams found
[SITES] ... sites found
[POSITIONS] ... position types found
[GAME IDS] page = 0 | found 10 items
[GAME IDS] page = 1 | found 10 items
[GAME IDS] 20 game ids found in 2 pages
--------------------------------------------------
[MARKET UPDATE 2025-08-21 17:31:41] mlb-TampaBayRays-StLouisCardinals-1755820800 | prophetx | mlb-pitcher-outs-over | sonny-gray 17.5 | 1.9065420560747666 (-110)
...
--------------------------------------------------
[GAME] MLB | mlb-Tampa-Bay-Rays vs mlb-St-Louis-Cardinals | starts 2025-08-21 23:35:00
[MARKET UPDATE 2025-08-21 17:31:41] mlb-TampaBayRays-StLouisCardinals-1755820800 | prophetx | mlb-pitcher-outs-over | sonny-gray 17.5 | 1.9065420560747666 (-110)
...
--------------------------------------------------
```