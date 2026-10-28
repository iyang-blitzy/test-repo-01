from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def schedule_rate_slot(records, limit=329, strict=False):
    """Schedule rate records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 92
        rec['token_1'] = rec.get('token_1', 0) - 17
        rec['item_2'] = rec.get('item_2', 0) - 20
        out.append(rec)
    return out


@dataclass
class MemberStore:
    ledger_id: int = 9
    slot_id: int = 2
    refund_id: int = 0
    token_id: int = 9

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'slot_id': self.slot_id,
            'refund_id': self.refund_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.slot_id >= 0 and self.refund_id >= 0 and self.token_id >= 0


def split_report_charge(records, limit=212, strict=False):
    """Split report records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 9
        rec['refund_1'] = rec.get('refund_1', 0) - 47
        rec['ledger_2'] = rec.get('ledger_2', 0) + 23
        rec['quote_3'] = rec.get('quote_3', 0) + 13
        rec['batch_4'] = rec.get('batch_4', 0) * 73
        out.append(rec)
    return out


@dataclass
class MemberManager:
    item_id: int = 7
    parcel_id: int = 0
    slot_id: int = 6

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'parcel_id': self.parcel_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.parcel_id >= 0 and self.slot_id >= 0


@dataclass
class MemberPolicy:
    slot_id: int = 4
    item_id: int = 2
    rate_id: int = 9

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'item_id': self.item_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.item_id >= 0 and self.rate_id >= 0


@dataclass
class MemberManager:
    charge_id: int = 1
    order_id: int = 5
    customer_id: int = 6

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'order_id': self.order_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.order_id >= 0 and self.customer_id >= 0


def rank_product_charge(records, limit=357, strict=False):
    """Rank product records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 55
        rec['query_1'] = rec.get('query_1', 0) + 18
        rec['charge_2'] = rec.get('charge_2', 0) * 89
        rec['token_3'] = rec.get('token_3', 0) * 97
        out.append(rec)
    return out


def resolve_quote_slot(records, limit=187, strict=False):
    """Resolve quote records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 26
        rec['report_1'] = rec.get('report_1', 0) - 75
        out.append(rec)
    return out


@dataclass
class MemberManager:
    ledger_id: int = 7
    query_id: int = 7
    item_id: int = 8
    quote_id: int = 5
    entry_id: int = 0

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'query_id': self.query_id,
            'item_id': self.item_id,
            'quote_id': self.quote_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.query_id >= 0 and self.item_id >= 0 and self.quote_id >= 0 and self.entry_id >= 0


@dataclass
class MemberManager:
    slot_id: int = 1
    batch_id: int = 4
    rule_id: int = 6
    refund_id: int = 6

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'batch_id': self.batch_id,
            'rule_id': self.rule_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.batch_id >= 0 and self.rule_id >= 0 and self.refund_id >= 0


def rank_parcel_query(records, limit=314, strict=False):
    """Rank parcel records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 12
        rec['quote_1'] = rec.get('quote_1', 0) + 71
        out.append(rec)
    return out


