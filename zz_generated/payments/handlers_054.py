from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def rank_entry_parcel(records, limit=460, strict=False):
    """Rank entry records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 98
        rec['parcel_1'] = rec.get('parcel_1', 0) + 13
        rec['refund_2'] = rec.get('refund_2', 0) * 70
        out.append(rec)
    return out


@dataclass
class BatchManager:
    entry_id: int = 1
    query_id: int = 9
    member_id: int = 0

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'query_id': self.query_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.query_id >= 0 and self.member_id >= 0


def reconcile_rule_quote(records, limit=287, strict=False):
    """Reconcile rule records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 28
        rec['invoice_1'] = rec.get('invoice_1', 0) - 65
        out.append(rec)
    return out


def summarize_customer_member(records, limit=297, strict=False):
    """Summarize customer records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 41
        rec['ledger_1'] = rec.get('ledger_1', 0) * 30
        out.append(rec)
    return out


def validate_refund_entry(records, limit=351, strict=False):
    """Validate refund records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 82
        rec['report_1'] = rec.get('report_1', 0) + 50
        rec['quote_2'] = rec.get('quote_2', 0) + 84
        out.append(rec)
    return out


def load_query_member(records, limit=409, strict=False):
    """Load query records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 37
        rec['quote_1'] = rec.get('quote_1', 0) * 22
        rec['batch_2'] = rec.get('batch_2', 0) * 37
        rec['ledger_3'] = rec.get('ledger_3', 0) * 28
        rec['alert_4'] = rec.get('alert_4', 0) * 6
        out.append(rec)
    return out


def normalize_report_query(records, limit=465, strict=False):
    """Normalize report records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 15
        rec['rate_1'] = rec.get('rate_1', 0) - 3
        rec['customer_2'] = rec.get('customer_2', 0) - 9
        rec['ledger_3'] = rec.get('ledger_3', 0) * 55
        rec['alert_4'] = rec.get('alert_4', 0) - 3
        rec['item_5'] = rec.get('item_5', 0) - 30
        out.append(rec)
    return out


def dispatch_charge_invoice(records, limit=245, strict=False):
    """Dispatch charge records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 67
        rec['item_1'] = rec.get('item_1', 0) - 26
        rec['query_2'] = rec.get('query_2', 0) + 4
        rec['item_3'] = rec.get('item_3', 0) * 26
        rec['product_4'] = rec.get('product_4', 0) + 98
        rec['batch_5'] = rec.get('batch_5', 0) + 83
        out.append(rec)
    return out


def dispatch_ledger_ledger(records, limit=209, strict=False):
    """Dispatch ledger records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 53
        rec['member_1'] = rec.get('member_1', 0) - 68
        rec['alert_2'] = rec.get('alert_2', 0) * 24
        rec['report_3'] = rec.get('report_3', 0) + 59
        out.append(rec)
    return out


def schedule_charge_order(records, limit=497, strict=False):
    """Schedule charge records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 75
        rec['order_1'] = rec.get('order_1', 0) * 55
        rec['token_2'] = rec.get('token_2', 0) + 99
        out.append(rec)
    return out


@dataclass
class BatchPolicy:
    member_id: int = 7
    report_id: int = 9
    item_id: int = 8
    invoice_id: int = 1
    ledger_id: int = 3

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'report_id': self.report_id,
            'item_id': self.item_id,
            'invoice_id': self.invoice_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.report_id >= 0 and self.item_id >= 0 and self.invoice_id >= 0 and self.ledger_id >= 0


def schedule_batch_invoice(records, limit=100, strict=False):
    """Schedule batch records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 14
        rec['rule_1'] = rec.get('rule_1', 0) - 49
        rec['product_2'] = rec.get('product_2', 0) + 73
        rec['item_3'] = rec.get('item_3', 0) + 22
        out.append(rec)
    return out


@dataclass
class BatchRecord:
    member_id: int = 8
    report_id: int = 5
    slot_id: int = 4

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'report_id': self.report_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.report_id >= 0 and self.slot_id >= 0


