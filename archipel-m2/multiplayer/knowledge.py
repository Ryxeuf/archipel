"""Public M2 chart. SQLite snapshots and receipts always keep the full atlas."""
import math


def peer_view(peer, viewer):
    # Ship samples retain their existing range. A shore scene is private unless shared.
    result = {key: peer[key] for key in ('id', 'x', 'y')}
    if 'radio' in peer:
        result['radio'] = peer['radio']
    same = peer.get('scene') and peer['scene'] == viewer.get('scene')
    pos = peer.get('pos') if same else None
    result.update(scene=peer['scene'] if same else None,
                  pos={k: pos[k] for k in ('x', 'y')} if pos else None)
    return result


def captain_view(world):
    """Project without mutating the simulation, including historical receipts."""
    seen = {key for key, value in world['seen'].items() if value}
    seen.add('p0')
    surveyed = world.get('cartography', {}).get('surveyed', world['seen'])
    markers = set()
    contract = world.get('contracts', {}).get('active')
    if contract:
        markers.add(contract['destination'])
    missions = []
    for mission in world.get('missions', []):
        if mission['status'] == 'available':
            mission = {k: v for k, v in mission.items() if k != 'destination'}
        elif mission['status'] in ('accepted', 'in_progress', 'objectives_complete'):
            markers.add(mission['destination']['id'])
        missions.append(mission)
    adventure = world.get('adventure') or {}
    if adventure.get('stage') == 'treasure' and adventure.get('treasure'):
        markers.add(adventure['treasure']['id'])

    chunks = {}
    for key, places in world['chunks'].items():
        points = []
        for place in places:
            pid = place['id']
            if pid in seen:
                points.append(place)
            elif pid in markers:
                points.append({k: place[k] for k in ('id', 'name', 'x', 'y', 'port', 'outpost') if k in place})
        if points:
            chunks[key] = points

    def known(entries):
        return {k: v for k, v in entries.items() if k in seen}

    def nearby(ships, regional=False):
        result = []
        me = world['ship']
        for index, ship in enumerate(ships):
            if math.hypot(me['x']-ship['x'], me['y']-ship['y']) > world.get('sight', 65):
                continue
            # A regional lane ID contains the coordinates of both endpoints.
            item = {k: ship[k] for k in ('name', 'x', 'y', 'goods', 'qty')}
            item['id'] = f'visible-{index}' if regional else ship['id']
            if regional:
                item['visible'] = True
            for field in ('at', 'target', 'origin'):
                item[field] = ship.get(field) if ship.get(field) in seen else None
            result.append(item)
        return result

    economy = world.get('economy') or {}
    ledger = {}
    for port, events in known(economy.get('ledger', {})).items():
        ledger[port] = [{k: v for k, v in event.items()
                         if k != 'merchantId' and (k != 'counterpart' or v in seen)}
                        for event in events]
    # A recruit list is useful at the current berth only.
    me = world['ship']
    pools = world.get('hirePools') or {}
    hires = {p['id']: pools[p['id']] for group in chunks.values() for p in group
             if p['id'] in pools and math.hypot(me['x']-p['x'], me['y']-p['y']) < 5}
    view = world.copy()
    for key in ('seed','density','spacing'):
        view.pop(key,None)
    view.pop('sight', None)
    view.update(chunks=chunks, missions=missions, npcs=nearby(world['npcs']),
                local={k: v for k, v in world['local'].items() if surveyed.get(k)},
                portLayouts=known(world.get('portLayouts', {})),
                hirePools=hires,
                economy=dict(ledger=ledger, observations=known(economy.get('observations', {})),
                             activated=known(economy.get('activated', {})),
                             ships=nearby(economy.get('ships', []), regional=True)))
    return view


def receipt_view(receipt):
    world = receipt['world']
    viewer = dict(scene=world.get('playerScene'))
    return dict(receipt, world=captain_view(world),
                peers=[peer_view(peer, viewer) for peer in receipt.get('peers', [])])
