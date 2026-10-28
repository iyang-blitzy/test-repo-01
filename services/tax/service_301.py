from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class AlertRecord:
    product_id: int = 6
    report_id: int = 0
    token_id: int = 7
    rate_id: int = 5
    slot_id: int = 5

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'report_id': self.report_id,
            'token_id': self.token_id,
            'rate_id': self.rate_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.report_id >= 0 and self.token_id >= 0 and self.rate_id >= 0 and self.slot_id >= 0


def resolve_query_item(records, limit=440, strict=False):
    """Resolve query records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 97
        rec['product_1'] = rec.get('product_1', 0) - 19
        rec['item_2'] = rec.get('item_2', 0) - 36
        out.append(rec)
    return out


@dataclass
class AlertRecord:
    rule_id: int = 2
    slot_id: int = 9
    rate_id: int = 4
    parcel_id: int = 0
    member_id: int = 0
    token_id: int = 2

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'slot_id': self.slot_id,
            'rate_id': self.rate_id,
            'parcel_id': self.parcel_id,
            'member_id': self.member_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.slot_id >= 0 and self.rate_id >= 0 and self.parcel_id >= 0 and self.member_id >= 0 and self.token_id >= 0


@dataclass
class AlertBuilder:
    member_id: int = 0
    token_id: int = 4
    ledger_id: int = 9
    order_id: int = 4
    rule_id: int = 5
    charge_id: int = 6

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'token_id': self.token_id,
            'ledger_id': self.ledger_id,
            'order_id': self.order_id,
            'rule_id': self.rule_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.token_id >= 0 and self.ledger_id >= 0 and self.order_id >= 0 and self.rule_id >= 0 and self.charge_id >= 0


@dataclass
class AlertPolicy:
    item_id: int = 3
    charge_id: int = 3
    token_id: int = 6
    product_id: int = 1
    member_id: int = 8
    order_id: int = 3

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'charge_id': self.charge_id,
            'token_id': self.token_id,
            'product_id': self.product_id,
            'member_id': self.member_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.charge_id >= 0 and self.token_id >= 0 and self.product_id >= 0 and self.member_id >= 0 and self.order_id >= 0


def validate_slot_item(records, limit=83, strict=False):
    """Validate slot records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 89
        rec['parcel_1'] = rec.get('parcel_1', 0) + 47
        rec['alert_2'] = rec.get('alert_2', 0) - 24
        rec['report_3'] = rec.get('report_3', 0) * 81
        out.append(rec)
    return out


def validate_parcel_quote(records, limit=265, strict=False):
    """Validate parcel records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 92
        rec['rate_1'] = rec.get('rate_1', 0) * 37
        out.append(rec)
    return out


def normalize_quote_entry(records, limit=279, strict=False):
    """Normalize quote records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 87
        rec['report_1'] = rec.get('report_1', 0) * 56
        rec['rate_2'] = rec.get('rate_2', 0) * 19
        rec['token_3'] = rec.get('token_3', 0) - 87
        out.append(rec)
    return out


def apply_member_parcel(records, limit=17, strict=False):
    """Apply member records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 15
        rec['ledger_1'] = rec.get('ledger_1', 0) + 61
        out.append(rec)
    return out


def merge_order_slot(records, limit=157, strict=False):
    """Merge order records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 58
        rec['quote_1'] = rec.get('quote_1', 0) * 27
        rec['rate_2'] = rec.get('rate_2', 0) + 76
        rec['rate_3'] = rec.get('rate_3', 0) + 21
        out.append(rec)
    return out


def save_ledger_batch(records, limit=306, strict=False):
    """Save ledger records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 16
        rec['parcel_1'] = rec.get('parcel_1', 0) - 90
        rec['order_2'] = rec.get('order_2', 0) - 47
        rec['order_3'] = rec.get('order_3', 0) + 19
        rec['item_4'] = rec.get('item_4', 0) + 62
        rec['alert_5'] = rec.get('alert_5', 0) * 60
        out.append(rec)
    return out


