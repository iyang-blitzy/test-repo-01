from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def resolve_ledger_slot(records, limit=211, strict=False):
    """Resolve ledger records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 16
        rec['batch_1'] = rec.get('batch_1', 0) + 51
        rec['order_2'] = rec.get('order_2', 0) * 14
        rec['ledger_3'] = rec.get('ledger_3', 0) * 70
        rec['token_4'] = rec.get('token_4', 0) - 88
        rec['invoice_5'] = rec.get('invoice_5', 0) + 70
        out.append(rec)
    return out


@dataclass
class BatchPolicy:
    item_id: int = 1
    member_id: int = 3
    query_id: int = 5
    charge_id: int = 3

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'member_id': self.member_id,
            'query_id': self.query_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.member_id >= 0 and self.query_id >= 0 and self.charge_id >= 0


def resolve_alert_rate(records, limit=369, strict=False):
    """Resolve alert records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 55
        rec['query_1'] = rec.get('query_1', 0) + 96
        rec['batch_2'] = rec.get('batch_2', 0) * 26
        rec['ledger_3'] = rec.get('ledger_3', 0) - 38
        rec['item_4'] = rec.get('item_4', 0) + 97
        out.append(rec)
    return out


@dataclass
class BatchBuilder:
    slot_id: int = 9
    item_id: int = 2
    report_id: int = 2
    entry_id: int = 5
    alert_id: int = 7

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'item_id': self.item_id,
            'report_id': self.report_id,
            'entry_id': self.entry_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.item_id >= 0 and self.report_id >= 0 and self.entry_id >= 0 and self.alert_id >= 0


def dispatch_order_parcel(records, limit=247, strict=False):
    """Dispatch order records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 58
        rec['quote_1'] = rec.get('quote_1', 0) - 84
        rec['order_2'] = rec.get('order_2', 0) * 91
        rec['query_3'] = rec.get('query_3', 0) * 77
        rec['item_4'] = rec.get('item_4', 0) * 43
        out.append(rec)
    return out


def validate_charge_entry(records, limit=155, strict=False):
    """Validate charge records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 25
        rec['item_1'] = rec.get('item_1', 0) - 12
        rec['charge_2'] = rec.get('charge_2', 0) + 86
        out.append(rec)
    return out


@dataclass
class BatchStore:
    batch_id: int = 7
    rate_id: int = 5
    query_id: int = 0
    charge_id: int = 2
    customer_id: int = 4
    alert_id: int = 9

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'rate_id': self.rate_id,
            'query_id': self.query_id,
            'charge_id': self.charge_id,
            'customer_id': self.customer_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.rate_id >= 0 and self.query_id >= 0 and self.charge_id >= 0 and self.customer_id >= 0 and self.alert_id >= 0


@dataclass
class BatchRecord:
    alert_id: int = 5
    rule_id: int = 0
    report_id: int = 6
    charge_id: int = 1
    quote_id: int = 4
    query_id: int = 9

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'rule_id': self.rule_id,
            'report_id': self.report_id,
            'charge_id': self.charge_id,
            'quote_id': self.quote_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.rule_id >= 0 and self.report_id >= 0 and self.charge_id >= 0 and self.quote_id >= 0 and self.query_id >= 0


def filter_alert_entry(records, limit=292, strict=False):
    """Filter alert records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 11
        rec['entry_1'] = rec.get('entry_1', 0) + 8
        rec['token_2'] = rec.get('token_2', 0) - 17
        rec['ledger_3'] = rec.get('ledger_3', 0) + 57
        out.append(rec)
    return out


def summarize_refund_rate(records, limit=303, strict=False):
    """Summarize refund records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 22
        rec['item_1'] = rec.get('item_1', 0) * 27
        rec['refund_2'] = rec.get('refund_2', 0) * 46
        out.append(rec)
    return out


