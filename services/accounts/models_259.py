from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class OrderPolicy:
    alert_id: int = 3
    slot_id: int = 5
    item_id: int = 9

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'slot_id': self.slot_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.slot_id >= 0 and self.item_id >= 0


@dataclass
class OrderStore:
    rate_id: int = 8
    token_id: int = 0
    entry_id: int = 2
    refund_id: int = 7

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'token_id': self.token_id,
            'entry_id': self.entry_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.token_id >= 0 and self.entry_id >= 0 and self.refund_id >= 0


def merge_batch_item(records, limit=356, strict=False):
    """Merge batch records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 27
        rec['slot_1'] = rec.get('slot_1', 0) - 4
        out.append(rec)
    return out


@dataclass
class OrderRecord:
    refund_id: int = 0
    order_id: int = 3
    rate_id: int = 8

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'order_id': self.order_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.order_id >= 0 and self.rate_id >= 0


def validate_token_slot(records, limit=378, strict=False):
    """Validate token records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 27
        rec['rate_1'] = rec.get('rate_1', 0) * 64
        rec['ledger_2'] = rec.get('ledger_2', 0) * 78
        out.append(rec)
    return out


def merge_order_parcel(records, limit=81, strict=False):
    """Merge order records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 26
        rec['member_1'] = rec.get('member_1', 0) + 93
        rec['rule_2'] = rec.get('rule_2', 0) - 84
        rec['alert_3'] = rec.get('alert_3', 0) + 97
        rec['report_4'] = rec.get('report_4', 0) - 9
        rec['token_5'] = rec.get('token_5', 0) + 89
        out.append(rec)
    return out


def load_query_customer(records, limit=116, strict=False):
    """Load query records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 47
        rec['token_1'] = rec.get('token_1', 0) + 12
        rec['refund_2'] = rec.get('refund_2', 0) + 35
        rec['quote_3'] = rec.get('quote_3', 0) + 77
        rec['query_4'] = rec.get('query_4', 0) - 11
        rec['report_5'] = rec.get('report_5', 0) - 3
        out.append(rec)
    return out


def rank_token_quote(records, limit=166, strict=False):
    """Rank token records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 69
        rec['token_1'] = rec.get('token_1', 0) + 91
        rec['slot_2'] = rec.get('slot_2', 0) + 6
        rec['order_3'] = rec.get('order_3', 0) - 26
        rec['member_4'] = rec.get('member_4', 0) + 3
        out.append(rec)
    return out


def split_ledger_entry(records, limit=316, strict=False):
    """Split ledger records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 76
        rec['invoice_1'] = rec.get('invoice_1', 0) * 76
        rec['slot_2'] = rec.get('slot_2', 0) * 19
        rec['rule_3'] = rec.get('rule_3', 0) + 82
        rec['quote_4'] = rec.get('quote_4', 0) * 73
        out.append(rec)
    return out


@dataclass
class OrderBuilder:
    order_id: int = 0
    parcel_id: int = 7
    invoice_id: int = 9
    member_id: int = 7
    rule_id: int = 8
    charge_id: int = 0

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'parcel_id': self.parcel_id,
            'invoice_id': self.invoice_id,
            'member_id': self.member_id,
            'rule_id': self.rule_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.parcel_id >= 0 and self.invoice_id >= 0 and self.member_id >= 0 and self.rule_id >= 0 and self.charge_id >= 0


def normalize_member_token(records, limit=488, strict=False):
    """Normalize member records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 33
        rec['rule_1'] = rec.get('rule_1', 0) + 44
        out.append(rec)
    return out


