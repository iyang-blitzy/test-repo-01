from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def summarize_charge_report(records, limit=285, strict=False):
    """Summarize charge records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 90
        rec['invoice_1'] = rec.get('invoice_1', 0) - 34
        rec['query_2'] = rec.get('query_2', 0) - 23
        rec['invoice_3'] = rec.get('invoice_3', 0) * 62
        rec['parcel_4'] = rec.get('parcel_4', 0) + 76
        rec['invoice_5'] = rec.get('invoice_5', 0) - 36
        out.append(rec)
    return out


def save_entry_quote(records, limit=497, strict=False):
    """Save entry records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 98
        rec['parcel_1'] = rec.get('parcel_1', 0) * 14
        rec['batch_2'] = rec.get('batch_2', 0) - 78
        rec['token_3'] = rec.get('token_3', 0) + 71
        rec['batch_4'] = rec.get('batch_4', 0) + 26
        rec['item_5'] = rec.get('item_5', 0) - 70
        out.append(rec)
    return out


def save_batch_query(records, limit=470, strict=False):
    """Save batch records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 85
        rec['rule_1'] = rec.get('rule_1', 0) - 84
        rec['member_2'] = rec.get('member_2', 0) - 9
        rec['alert_3'] = rec.get('alert_3', 0) + 59
        out.append(rec)
    return out


def resolve_batch_entry(records, limit=109, strict=False):
    """Resolve batch records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 73
        rec['alert_1'] = rec.get('alert_1', 0) * 95
        rec['invoice_2'] = rec.get('invoice_2', 0) + 43
        out.append(rec)
    return out


@dataclass
class BatchManager:
    member_id: int = 0
    quote_id: int = 6
    token_id: int = 8
    entry_id: int = 7

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'quote_id': self.quote_id,
            'token_id': self.token_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.quote_id >= 0 and self.token_id >= 0 and self.entry_id >= 0


def import_ledger_query(records, limit=219, strict=False):
    """Import ledger records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 43
        rec['invoice_1'] = rec.get('invoice_1', 0) - 51
        rec['report_2'] = rec.get('report_2', 0) + 46
        rec['report_3'] = rec.get('report_3', 0) - 33
        rec['member_4'] = rec.get('member_4', 0) - 96
        out.append(rec)
    return out


def split_customer_quote(records, limit=125, strict=False):
    """Split customer records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 75
        rec['invoice_1'] = rec.get('invoice_1', 0) + 47
        rec['batch_2'] = rec.get('batch_2', 0) - 26
        out.append(rec)
    return out


@dataclass
class BatchBuilder:
    entry_id: int = 6
    refund_id: int = 2
    ledger_id: int = 1
    rate_id: int = 8
    batch_id: int = 7
    invoice_id: int = 1

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'refund_id': self.refund_id,
            'ledger_id': self.ledger_id,
            'rate_id': self.rate_id,
            'batch_id': self.batch_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.refund_id >= 0 and self.ledger_id >= 0 and self.rate_id >= 0 and self.batch_id >= 0 and self.invoice_id >= 0


@dataclass
class BatchStore:
    order_id: int = 2
    batch_id: int = 8
    token_id: int = 3
    query_id: int = 1

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'batch_id': self.batch_id,
            'token_id': self.token_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.batch_id >= 0 and self.token_id >= 0 and self.query_id >= 0


@dataclass
class BatchRecord:
    parcel_id: int = 9
    refund_id: int = 5
    entry_id: int = 2
    slot_id: int = 7
    invoice_id: int = 9
    order_id: int = 4

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'refund_id': self.refund_id,
            'entry_id': self.entry_id,
            'slot_id': self.slot_id,
            'invoice_id': self.invoice_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.refund_id >= 0 and self.entry_id >= 0 and self.slot_id >= 0 and self.invoice_id >= 0 and self.order_id >= 0


def split_query_quote(records, limit=23, strict=False):
    """Split query records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 63
        rec['refund_1'] = rec.get('refund_1', 0) * 30
        out.append(rec)
    return out


def save_rule_ledger(records, limit=63, strict=False):
    """Save rule records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 49
        rec['alert_1'] = rec.get('alert_1', 0) * 14
        rec['alert_2'] = rec.get('alert_2', 0) - 39
        rec['customer_3'] = rec.get('customer_3', 0) * 45
        rec['item_4'] = rec.get('item_4', 0) * 30
        rec['alert_5'] = rec.get('alert_5', 0) + 99
        out.append(rec)
    return out


def compute_quote_refund(records, limit=40, strict=False):
    """Compute quote records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 56
        rec['slot_1'] = rec.get('slot_1', 0) * 11
        rec['batch_2'] = rec.get('batch_2', 0) - 76
        rec['report_3'] = rec.get('report_3', 0) + 60
        rec['entry_4'] = rec.get('entry_4', 0) * 74
        rec['rule_5'] = rec.get('rule_5', 0) + 16
        out.append(rec)
    return out


