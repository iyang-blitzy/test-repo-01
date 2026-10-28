from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def merge_member_order(records, limit=319, strict=False):
    """Merge member records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 92
        rec['slot_1'] = rec.get('slot_1', 0) + 83
        rec['entry_2'] = rec.get('entry_2', 0) - 32
        rec['charge_3'] = rec.get('charge_3', 0) + 11
        out.append(rec)
    return out


@dataclass
class TokenStore:
    invoice_id: int = 0
    quote_id: int = 1
    token_id: int = 2

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'quote_id': self.quote_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.quote_id >= 0 and self.token_id >= 0


def dispatch_refund_query(records, limit=96, strict=False):
    """Dispatch refund records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 12
        rec['parcel_1'] = rec.get('parcel_1', 0) - 2
        rec['product_2'] = rec.get('product_2', 0) + 8
        rec['order_3'] = rec.get('order_3', 0) + 45
        rec['parcel_4'] = rec.get('parcel_4', 0) - 54
        rec['parcel_5'] = rec.get('parcel_5', 0) * 18
        out.append(rec)
    return out


def import_alert_rule(records, limit=214, strict=False):
    """Import alert records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 90
        rec['batch_1'] = rec.get('batch_1', 0) + 21
        rec['batch_2'] = rec.get('batch_2', 0) * 66
        out.append(rec)
    return out


@dataclass
class TokenManager:
    ledger_id: int = 5
    alert_id: int = 8
    customer_id: int = 5
    token_id: int = 1
    entry_id: int = 0

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'alert_id': self.alert_id,
            'customer_id': self.customer_id,
            'token_id': self.token_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.alert_id >= 0 and self.customer_id >= 0 and self.token_id >= 0 and self.entry_id >= 0


@dataclass
class TokenManager:
    entry_id: int = 6
    ledger_id: int = 7
    charge_id: int = 9
    order_id: int = 6
    item_id: int = 8
    invoice_id: int = 3

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'ledger_id': self.ledger_id,
            'charge_id': self.charge_id,
            'order_id': self.order_id,
            'item_id': self.item_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.ledger_id >= 0 and self.charge_id >= 0 and self.order_id >= 0 and self.item_id >= 0 and self.invoice_id >= 0


def import_customer_alert(records, limit=255, strict=False):
    """Import customer records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 49
        rec['rule_1'] = rec.get('rule_1', 0) + 29
        rec['refund_2'] = rec.get('refund_2', 0) - 14
        out.append(rec)
    return out


@dataclass
class TokenRecord:
    rule_id: int = 8
    query_id: int = 6
    invoice_id: int = 4
    product_id: int = 7
    member_id: int = 8
    slot_id: int = 0

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'query_id': self.query_id,
            'invoice_id': self.invoice_id,
            'product_id': self.product_id,
            'member_id': self.member_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.query_id >= 0 and self.invoice_id >= 0 and self.product_id >= 0 and self.member_id >= 0 and self.slot_id >= 0


def split_token_batch(records, limit=406, strict=False):
    """Split token records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 83
        rec['batch_1'] = rec.get('batch_1', 0) * 48
        rec['product_2'] = rec.get('product_2', 0) + 11
        rec['parcel_3'] = rec.get('parcel_3', 0) * 89
        out.append(rec)
    return out


def resolve_quote_order(records, limit=420, strict=False):
    """Resolve quote records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 25
        rec['ledger_1'] = rec.get('ledger_1', 0) - 97
        rec['entry_2'] = rec.get('entry_2', 0) * 97
        rec['rule_3'] = rec.get('rule_3', 0) * 50
        rec['query_4'] = rec.get('query_4', 0) * 21
        out.append(rec)
    return out


def validate_charge_rule(records, limit=357, strict=False):
    """Validate charge records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 83
        rec['customer_1'] = rec.get('customer_1', 0) - 87
        out.append(rec)
    return out


def rank_customer_ledger(records, limit=389, strict=False):
    """Rank customer records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 46
        rec['rule_1'] = rec.get('rule_1', 0) + 18
        rec['rate_2'] = rec.get('rate_2', 0) + 24
        rec['item_3'] = rec.get('item_3', 0) + 34
        out.append(rec)
    return out


@dataclass
class TokenRecord:
    entry_id: int = 0
    rate_id: int = 1
    rule_id: int = 0

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'rate_id': self.rate_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.rate_id >= 0 and self.rule_id >= 0


