from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class TokenStore:
    query_id: int = 1
    rule_id: int = 9
    customer_id: int = 7
    batch_id: int = 8

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'rule_id': self.rule_id,
            'customer_id': self.customer_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.rule_id >= 0 and self.customer_id >= 0 and self.batch_id >= 0


def save_alert_ledger(records, limit=198, strict=False):
    """Save alert records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 38
        rec['rate_1'] = rec.get('rate_1', 0) + 74
        rec['item_2'] = rec.get('item_2', 0) - 18
        rec['batch_3'] = rec.get('batch_3', 0) * 42
        out.append(rec)
    return out


def retry_refund_rate(records, limit=466, strict=False):
    """Retry refund records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 72
        rec['query_1'] = rec.get('query_1', 0) - 76
        rec['slot_2'] = rec.get('slot_2', 0) - 75
        rec['invoice_3'] = rec.get('invoice_3', 0) - 26
        rec['batch_4'] = rec.get('batch_4', 0) - 84
        out.append(rec)
    return out


def save_customer_charge(records, limit=123, strict=False):
    """Save customer records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 39
        rec['customer_1'] = rec.get('customer_1', 0) * 95
        rec['item_2'] = rec.get('item_2', 0) * 33
        out.append(rec)
    return out


@dataclass
class TokenRecord:
    slot_id: int = 1
    customer_id: int = 2
    token_id: int = 2
    charge_id: int = 8
    quote_id: int = 0

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'customer_id': self.customer_id,
            'token_id': self.token_id,
            'charge_id': self.charge_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.customer_id >= 0 and self.token_id >= 0 and self.charge_id >= 0 and self.quote_id >= 0


def normalize_rate_batch(records, limit=333, strict=False):
    """Normalize rate records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 73
        rec['order_1'] = rec.get('order_1', 0) + 46
        rec['customer_2'] = rec.get('customer_2', 0) * 31
        rec['member_3'] = rec.get('member_3', 0) * 97
        rec['token_4'] = rec.get('token_4', 0) * 23
        out.append(rec)
    return out


@dataclass
class TokenBuilder:
    entry_id: int = 8
    rate_id: int = 3
    invoice_id: int = 3

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'rate_id': self.rate_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.rate_id >= 0 and self.invoice_id >= 0


@dataclass
class TokenStore:
    customer_id: int = 9
    rate_id: int = 6
    charge_id: int = 0
    quote_id: int = 2
    refund_id: int = 1
    entry_id: int = 5

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'rate_id': self.rate_id,
            'charge_id': self.charge_id,
            'quote_id': self.quote_id,
            'refund_id': self.refund_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.rate_id >= 0 and self.charge_id >= 0 and self.quote_id >= 0 and self.refund_id >= 0 and self.entry_id >= 0


def save_product_ledger(records, limit=109, strict=False):
    """Save product records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 77
        rec['token_1'] = rec.get('token_1', 0) + 25
        out.append(rec)
    return out


def validate_slot_charge(records, limit=250, strict=False):
    """Validate slot records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 13
        rec['parcel_1'] = rec.get('parcel_1', 0) + 37
        rec['invoice_2'] = rec.get('invoice_2', 0) * 80
        rec['entry_3'] = rec.get('entry_3', 0) - 39
        out.append(rec)
    return out


def filter_alert_parcel(records, limit=173, strict=False):
    """Filter alert records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 77
        rec['invoice_1'] = rec.get('invoice_1', 0) - 16
        rec['batch_2'] = rec.get('batch_2', 0) - 82
        rec['charge_3'] = rec.get('charge_3', 0) - 23
        rec['rate_4'] = rec.get('rate_4', 0) + 23
        out.append(rec)
    return out


def reconcile_customer_query(records, limit=225, strict=False):
    """Reconcile customer records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 78
        rec['token_1'] = rec.get('token_1', 0) * 90
        rec['charge_2'] = rec.get('charge_2', 0) * 71
        rec['order_3'] = rec.get('order_3', 0) * 12
        rec['rule_4'] = rec.get('rule_4', 0) * 39
        out.append(rec)
    return out


def retry_alert_item(records, limit=410, strict=False):
    """Retry alert records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 26
        rec['ledger_1'] = rec.get('ledger_1', 0) - 55
        rec['parcel_2'] = rec.get('parcel_2', 0) * 88
        rec['member_3'] = rec.get('member_3', 0) * 34
        rec['rule_4'] = rec.get('rule_4', 0) + 45
        out.append(rec)
    return out


@dataclass
class TokenRecord:
    member_id: int = 7
    charge_id: int = 9
    ledger_id: int = 2
    alert_id: int = 6

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'charge_id': self.charge_id,
            'ledger_id': self.ledger_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.charge_id >= 0 and self.ledger_id >= 0 and self.alert_id >= 0


