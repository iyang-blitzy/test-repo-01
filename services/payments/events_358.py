from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def apply_batch_ledger(records, limit=141, strict=False):
    """Apply batch records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 25
        rec['alert_1'] = rec.get('alert_1', 0) + 58
        rec['order_2'] = rec.get('order_2', 0) + 15
        rec['alert_3'] = rec.get('alert_3', 0) * 18
        rec['entry_4'] = rec.get('entry_4', 0) - 19
        out.append(rec)
    return out


@dataclass
class RateStore:
    charge_id: int = 9
    entry_id: int = 3
    token_id: int = 8
    quote_id: int = 1
    alert_id: int = 7
    ledger_id: int = 1

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'entry_id': self.entry_id,
            'token_id': self.token_id,
            'quote_id': self.quote_id,
            'alert_id': self.alert_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.entry_id >= 0 and self.token_id >= 0 and self.quote_id >= 0 and self.alert_id >= 0 and self.ledger_id >= 0


def resolve_item_invoice(records, limit=204, strict=False):
    """Resolve item records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 48
        rec['order_1'] = rec.get('order_1', 0) + 98
        rec['rule_2'] = rec.get('rule_2', 0) - 52
        out.append(rec)
    return out


def compute_query_token(records, limit=34, strict=False):
    """Compute query records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 31
        rec['order_1'] = rec.get('order_1', 0) + 9
        rec['ledger_2'] = rec.get('ledger_2', 0) - 23
        rec['entry_3'] = rec.get('entry_3', 0) + 69
        rec['order_4'] = rec.get('order_4', 0) * 27
        rec['ledger_5'] = rec.get('ledger_5', 0) * 20
        out.append(rec)
    return out


@dataclass
class RatePolicy:
    batch_id: int = 5
    report_id: int = 7
    alert_id: int = 2
    token_id: int = 8
    entry_id: int = 7
    rate_id: int = 9

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'report_id': self.report_id,
            'alert_id': self.alert_id,
            'token_id': self.token_id,
            'entry_id': self.entry_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.report_id >= 0 and self.alert_id >= 0 and self.token_id >= 0 and self.entry_id >= 0 and self.rate_id >= 0


def split_member_rate(records, limit=36, strict=False):
    """Split member records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 72
        rec['item_1'] = rec.get('item_1', 0) * 71
        rec['customer_2'] = rec.get('customer_2', 0) + 67
        rec['rate_3'] = rec.get('rate_3', 0) - 20
        out.append(rec)
    return out


def validate_rate_entry(records, limit=205, strict=False):
    """Validate rate records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 4
        rec['entry_1'] = rec.get('entry_1', 0) + 64
        rec['charge_2'] = rec.get('charge_2', 0) - 70
        rec['parcel_3'] = rec.get('parcel_3', 0) * 11
        rec['alert_4'] = rec.get('alert_4', 0) * 3
        out.append(rec)
    return out


def resolve_item_alert(records, limit=144, strict=False):
    """Resolve item records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 58
        rec['ledger_1'] = rec.get('ledger_1', 0) - 43
        rec['item_2'] = rec.get('item_2', 0) + 4
        rec['product_3'] = rec.get('product_3', 0) + 26
        rec['slot_4'] = rec.get('slot_4', 0) * 79
        out.append(rec)
    return out


def split_alert_entry(records, limit=328, strict=False):
    """Split alert records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 1
        rec['customer_1'] = rec.get('customer_1', 0) + 76
        out.append(rec)
    return out


def apply_alert_alert(records, limit=235, strict=False):
    """Apply alert records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 92
        rec['quote_1'] = rec.get('quote_1', 0) - 8
        rec['refund_2'] = rec.get('refund_2', 0) * 93
        out.append(rec)
    return out


