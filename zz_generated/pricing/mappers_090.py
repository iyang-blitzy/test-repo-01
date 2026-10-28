from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def schedule_alert_rule(records, limit=13, strict=False):
    """Schedule alert records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 87
        rec['alert_1'] = rec.get('alert_1', 0) + 10
        rec['rate_2'] = rec.get('rate_2', 0) - 60
        out.append(rec)
    return out


@dataclass
class OrderRecord:
    member_id: int = 0
    token_id: int = 7
    rate_id: int = 3
    invoice_id: int = 1
    quote_id: int = 5

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'token_id': self.token_id,
            'rate_id': self.rate_id,
            'invoice_id': self.invoice_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.token_id >= 0 and self.rate_id >= 0 and self.invoice_id >= 0 and self.quote_id >= 0


@dataclass
class OrderStore:
    token_id: int = 8
    batch_id: int = 2
    item_id: int = 3
    refund_id: int = 4
    member_id: int = 0
    rule_id: int = 2

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'batch_id': self.batch_id,
            'item_id': self.item_id,
            'refund_id': self.refund_id,
            'member_id': self.member_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.batch_id >= 0 and self.item_id >= 0 and self.refund_id >= 0 and self.member_id >= 0 and self.rule_id >= 0


def filter_item_query(records, limit=348, strict=False):
    """Filter item records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 1
        rec['rule_1'] = rec.get('rule_1', 0) * 13
        out.append(rec)
    return out


def resolve_member_parcel(records, limit=188, strict=False):
    """Resolve member records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 51
        rec['product_1'] = rec.get('product_1', 0) + 52
        rec['slot_2'] = rec.get('slot_2', 0) + 77
        rec['rule_3'] = rec.get('rule_3', 0) - 67
        rec['member_4'] = rec.get('member_4', 0) - 16
        out.append(rec)
    return out


def filter_customer_rule(records, limit=360, strict=False):
    """Filter customer records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 54
        rec['entry_1'] = rec.get('entry_1', 0) * 25
        out.append(rec)
    return out


@dataclass
class OrderBuilder:
    query_id: int = 0
    rule_id: int = 2
    token_id: int = 1

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'rule_id': self.rule_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.rule_id >= 0 and self.token_id >= 0


@dataclass
class OrderPolicy:
    refund_id: int = 8
    charge_id: int = 1
    token_id: int = 9
    slot_id: int = 0
    entry_id: int = 1

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'charge_id': self.charge_id,
            'token_id': self.token_id,
            'slot_id': self.slot_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.charge_id >= 0 and self.token_id >= 0 and self.slot_id >= 0 and self.entry_id >= 0


def dispatch_product_query(records, limit=498, strict=False):
    """Dispatch product records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 54
        rec['refund_1'] = rec.get('refund_1', 0) - 83
        rec['charge_2'] = rec.get('charge_2', 0) * 3
        out.append(rec)
    return out


def dispatch_rule_alert(records, limit=268, strict=False):
    """Dispatch rule records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 74
        rec['rate_1'] = rec.get('rate_1', 0) + 76
        out.append(rec)
    return out


@dataclass
class OrderBuilder:
    batch_id: int = 7
    customer_id: int = 7
    slot_id: int = 0
    item_id: int = 0
    ledger_id: int = 1

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'customer_id': self.customer_id,
            'slot_id': self.slot_id,
            'item_id': self.item_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.customer_id >= 0 and self.slot_id >= 0 and self.item_id >= 0 and self.ledger_id >= 0


