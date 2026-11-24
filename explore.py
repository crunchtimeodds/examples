# imports
import os
import requests
import datetime
from dotenv import load_dotenv
load_dotenv()

# request auth
API_KEY = os.getenv('API_KEY')
HEADERS = {
  'x-api-key': API_KEY,
  'Content-Type': 'application/json',
}

# every plan has the same endpoints; plans differ only by monthly requests,
# and every call to a protected /api/v1 endpoint uses one request
API_DOMAIN = 'https://crunchtimeodds.com/api'
API_ENDPOINT = f'{API_DOMAIN}/v1'

# api endpoints
HEALTH_ENDPOINT = f'{API_DOMAIN}/health'
SITES_ENDPOINT = f'{API_ENDPOINT}/sites'
TEAMS_ENDPOINT = f'{API_ENDPOINT}/teams'
POSITIONS_ENDPOINT = f'{API_ENDPOINT}/positions'
GAMEIDS_ENDPOINT = f'{API_ENDPOINT}/game_ids'
GAME_ENDPOINT = f'{API_ENDPOINT}/game'
MARKETS_ENDPOINT = f'{API_ENDPOINT}/markets'

# paginated endpoints return 10 items per call; `page` is the item offset (0, 10, 20, ...)
PAGE_SIZE = 10

def american(dec):
  """ decimal odds -> american odds """
  if dec >= 2.0:
    return f"+{round((dec - 1) * 100)}"
  return f"{round(-100 / (dec - 1))}" if dec > 1.0 else "NONE"

def pretty_print_market(m):
  """ pretty print one market (odds snapshot) """
  print(
    f"[MARKET UPDATE {datetime.datetime.fromtimestamp(m['updated_at'])}] "+
    f"{m['game_id']} | "+
    f"{m['site_id']} | "+
    f"{m['position_id']} | "+
    f"{m['side']} {m['line']} | "+
    f"{m['odds']} ({american(m['odds'])})"
  )

def get_health():
  """ health check """
  resp = requests.get(HEALTH_ENDPOINT, headers=HEADERS)
  if (resp.status_code == 200):
    print(f"[HEALTH] {resp.json()}")

def get_teams():
  """ all teams """
  teams = []
  resp = requests.get(TEAMS_ENDPOINT, headers=HEADERS)
  if (resp.status_code == 200):
    teams = [d['team_id'] for d in resp.json()]
  print(f"[TEAMS] {len(teams)} teams found")
  return teams

def get_sites():
  """ all sites """
  sites = []
  resp = requests.get(SITES_ENDPOINT, headers=HEADERS)
  if (resp.status_code == 200):
    sites = [d['site_id'] for d in resp.json()]
  print(f"[SITES] {len(sites)} sites found")
  return sites

def get_positions():
  """ all position types (e.g. nba-moneyline, nba-point-spread, nba-total-points-over) """
  positions = []
  resp = requests.get(POSITIONS_ENDPOINT, headers=HEADERS)
  if (resp.status_code == 200):
    positions = [d['position_id'] for d in resp.json()]
  print(f"[POSITIONS] {len(positions)} position types found")
  return positions

def get_game_ids(n_pages=2):
  """ game ids for page(s), most recent start time first """
  game_ids = []
  for page in range(0,n_pages):
    pg = page * PAGE_SIZE
    resp = requests.get(
      f'{GAMEIDS_ENDPOINT}?page={pg}',
      headers=HEADERS
    )
    if (resp.status_code == 200):
      print(f"[GAME IDS] page = {page} | found {len(resp.json())} items")
      game_ids.extend([d['game_id'] for d in resp.json()])
  print(f"[GAME IDS] {len(game_ids)} game ids found in {n_pages} pages")
  return game_ids

def get_game(game_id):
  """ game details (teams, start time, scores) """
  resp = requests.get(GAME_ENDPOINT, params={'game_id': game_id}, headers=HEADERS)
  if (resp.status_code == 200):
    g = resp.json()
    print(f"[GAME] {g['league'].upper()} | {g['t1_id']} vs {g['t2_id']} | starts {datetime.datetime.fromtimestamp(g['t_time'])}")
    return g
  return None

def print_markets(game_id=None, site_id=None, position_id=None, n_pages=1):
  """ latest market updates (newest first), optionally filtered by game, site and/or position """
  params = {k: v for k, v in {'game_id': game_id, 'site_id': site_id, 'position_id': position_id}.items() if v}
  for page in range(0,n_pages):
    resp = requests.get(
      MARKETS_ENDPOINT,
      params={**params, 'page': page * PAGE_SIZE},
      headers=HEADERS
    )
    if (resp.status_code == 200):
      for m in resp.json():
        pretty_print_market(m)

if __name__ == '__main__':
  # 12 requests from your monthly quota (health is free)
  get_health()
  teams = get_teams()
  sites = get_sites()
  positions = get_positions()
  game_ids = get_game_ids()
  print('-'*50)
  print_markets()
  print('-'*50)
  for game_id in game_ids[:3]:
    get_game(game_id)
    print_markets(game_id=game_id)
    print('-'*50)